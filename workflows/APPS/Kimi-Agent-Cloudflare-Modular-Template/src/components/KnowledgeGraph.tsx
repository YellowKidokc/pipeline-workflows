// ============================================
// KNOWLEDGE GRAPH COMPONENT
// D3 force-directed graph for 188 axioms
// ============================================

import { useEffect, useRef, useState } from 'react';
import * as d3 from 'd3';
import { cn } from '@/lib/utils';
import type { GraphData, GraphNode, GraphEdge } from '@/types';

interface KnowledgeGraphProps {
  data: GraphData;
  selectedNodeId?: string;
  onNodeClick?: (nodeId: string) => void;
  width?: number;
  height?: number;
  className?: string;
  mini?: boolean;
}

// Domain color mapping
const domainColors: Record<string, string> = {
  ontology: '#22c55e',
  'information-theory': '#f97316',
  physics: '#06b6d4',
  computation: '#8b5cf6',
  theology: '#a855f7',
  consciousness: '#ec4899',
  quantum: '#3b82f6',
  scripture: '#f59e0b',
  evidence: '#10b981',
  unknown: '#6b7280',
};

export function KnowledgeGraph({
  data,
  selectedNodeId,
  onNodeClick,
  width = 800,
  height = 600,
  className,
  mini = false,
}: KnowledgeGraphProps) {
  const svgRef = useRef<SVGSVGElement>(null);
  const containerRef = useRef<HTMLDivElement>(null);
  const [dimensions, setDimensions] = useState({ width, height });

  // Handle responsive sizing
  useEffect(() => {
    if (!containerRef.current || !mini) return;

    const resizeObserver = new ResizeObserver((entries) => {
      for (const entry of entries) {
        const { width: w } = entry.contentRect;
        setDimensions({ width: w, height: mini ? 200 : height });
      }
    });

    resizeObserver.observe(containerRef.current);
    return () => resizeObserver.disconnect();
  }, [mini, height]);

  // Render D3 graph
  useEffect(() => {
    if (!svgRef.current || data.nodes.length === 0) return;

    const svg = d3.select(svgRef.current);
    svg.selectAll('*').remove();

    const { width: w, height: h } = dimensions;
    const margin = { top: 20, right: 20, bottom: 20, left: 20 };
    const innerWidth = w - margin.left - margin.right;
    const innerHeight = h - margin.top - margin.bottom;

    // Create container group
    const g = svg
      .append('g')
      .attr('transform', `translate(${margin.left},${margin.top})`);

    // Add zoom behavior
    const zoom = d3.zoom<SVGSVGElement, unknown>()
      .scaleExtent([0.1, 4])
      .on('zoom', (event) => {
        g.attr('transform', event.transform);
      });

    svg.call(zoom);

    // Prepare data
    const nodes: d3.SimulationNodeDatum & GraphNode[] = data.nodes.map(n => ({ ...n }));
    const links: (d3.SimulationLinkDatum<GraphNode> & GraphEdge)[] = data.edges.map(e => ({ ...e }));

    // Create force simulation
    const simulation = d3.forceSimulation<GraphNode>(nodes)
      .force('link', d3.forceLink<GraphNode, GraphEdge>(links)
        .id(d => d.id)
        .distance(mini ? 30 : 80)
      )
      .force('charge', d3.forceManyBody().strength(mini ? -50 : -150))
      .force('center', d3.forceCenter(innerWidth / 2, innerHeight / 2))
      .force('collision', d3.forceCollide().radius(d => Math.sqrt((d as GraphNode).bridgeScore || 5) * (mini ? 3 : 6) + 5));

    // Create arrow marker for directed edges
    svg.append('defs')
      .append('marker')
      .attr('id', 'arrowhead')
      .attr('viewBox', '0 -5 10 10')
      .attr('refX', mini ? 15 : 25)
      .attr('refY', 0)
      .attr('markerWidth', 6)
      .attr('markerHeight', 6)
      .attr('orient', 'auto')
      .append('path')
      .attr('d', 'M0,-5L10,0L0,5')
      .attr('fill', 'hsl(45 80% 52% / 0.5)');

    // Create links
    const link = g.append('g')
      .attr('class', 'links')
      .selectAll('line')
      .data(links)
      .enter()
      .append('line')
      .attr('stroke', 'hsl(45 80% 52% / 0.3)')
      .attr('stroke-width', 1)
      .attr('stroke-dasharray', d => d.type === 'depends' ? '4 2' : 'none')
      .attr('marker-end', 'url(#arrowhead)');

    // Create nodes
    const node = g.append('g')
      .attr('class', 'nodes')
      .selectAll('g')
      .data(nodes)
      .enter()
      .append('g')
      .attr('class', 'node')
      .style('cursor', onNodeClick ? 'pointer' : 'default')
      .call(d3.drag<SVGGElement, GraphNode>()
        .on('start', (event, d) => {
          if (!event.active) simulation.alphaTarget(0.3).restart();
          d.fx = d.x;
          d.fy = d.y;
        })
        .on('drag', (event, d) => {
          d.fx = event.x;
          d.fy = event.y;
        })
        .on('end', (event, d) => {
          if (!event.active) simulation.alphaTarget(0);
          d.fx = null;
          d.fy = null;
        })
      );

    // Add node circles
    node.append('circle')
      .attr('r', d => Math.sqrt(d.bridgeScore) * (mini ? 2 : 4) + 3)
      .attr('fill', d => domainColors[d.domain] || domainColors.unknown)
      .attr('stroke', d => d.id === selectedNodeId ? '#fbbf24' : '#1f2937')
      .attr('stroke-width', d => d.id === selectedNodeId ? 3 : 1)
      .attr('opacity', d => {
        if (!selectedNodeId) return 0.9;
        return d.id === selectedNodeId ? 1 : 0.4;
      })
      .on('click', (event, d) => {
        event.stopPropagation();
        onNodeClick?.(d.id);
      });

    // Add node labels (only if not mini or for selected node)
    if (!mini) {
      node.append('text')
        .text(d => d.id)
        .attr('x', d => Math.sqrt(d.bridgeScore) * 4 + 8)
        .attr('y', 4)
        .attr('font-size', '10px')
        .attr('font-family', 'JetBrains Mono, monospace')
        .attr('fill', '#e5e7eb')
        .attr('opacity', d => {
          if (!selectedNodeId) return 0.8;
          return d.id === selectedNodeId ? 1 : 0.3;
        });
    }

    // Add title tooltip
    node.append('title')
      .text(d => `${d.id}: ${d.title} (${d.domain})`);

    // Update positions on tick
    simulation.on('tick', () => {
      link
        .attr('x1', d => (d.source as GraphNode).x || 0)
        .attr('y1', d => (d.source as GraphNode).y || 0)
        .attr('x2', d => (d.target as GraphNode).x || 0)
        .attr('y2', d => (d.target as GraphNode).y || 0);

      node.attr('transform', d => `translate(${d.x},${d.y})`);
    });

    // Cleanup
    return () => {
      simulation.stop();
    };
  }, [data, dimensions, selectedNodeId, onNodeClick, mini]);

  return (
    <div 
      ref={containerRef}
      className={cn(
        'relative bg-card border border-border overflow-hidden',
        className
      )}
    >
      <svg
        ref={svgRef}
        width={dimensions.width}
        height={dimensions.height}
        className="w-full h-full"
      />
      
      {/* Legend (only for full view) */}
      {!mini && (
        <div className="absolute bottom-4 left-4 p-3 bg-card/90 border border-border">
          <div className="text-xs font-medium text-muted-foreground uppercase tracking-wider mb-2">
            Domains
          </div>
          <div className="grid grid-cols-2 gap-x-4 gap-y-1">
            {Object.entries(domainColors).slice(0, 6).map(([domain, color]) => (
              <div key={domain} className="flex items-center gap-2">
                <div 
                  className="w-2 h-2 rounded-full" 
                  style={{ backgroundColor: color }}
                />
                <span className="text-xs text-muted-foreground capitalize">
                  {domain.replace('-', ' ')}
                </span>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Node count */}
      <div className="absolute top-2 right-2 px-2 py-1 bg-card/90 border border-border text-xs text-muted-foreground">
        {data.nodes.length} nodes
      </div>
    </div>
  );
}

// ============================================
// MINI KNOWLEDGE GRAPH (for sidebar)
// ============================================

interface MiniKnowledgeGraphProps {
  data: GraphData;
  selectedNodeId?: string;
  onNodeClick?: (nodeId: string) => void;
  className?: string;
}

export function MiniKnowledgeGraph({
  data,
  selectedNodeId,
  onNodeClick,
  className,
}: MiniKnowledgeGraphProps) {
  return (
    <KnowledgeGraph
      data={data}
      selectedNodeId={selectedNodeId}
      onNodeClick={onNodeClick}
      mini
      className={className}
    />
  );
}

// ============================================
// FULL KNOWLEDGE GRAPH PAGE
// ============================================

interface KnowledgeGraphPageProps {
  data: GraphData;
  selectedNodeId?: string;
  onNodeClick?: (nodeId: string) => void;
  onClose?: () => void;
}

export function KnowledgeGraphPage({
  data,
  selectedNodeId,
  onNodeClick,
  onClose,
}: KnowledgeGraphPageProps) {
  return (
    <div className="fixed inset-0 z-50 bg-background/95 backdrop-blur-sm">
      <div className="h-full flex flex-col">
        {/* Header */}
        <div className="flex items-center justify-between px-6 py-4 border-b border-border">
          <div>
            <h2 className="text-lg font-semibold text-foreground">Knowledge Graph</h2>
            <p className="text-sm text-muted-foreground">
              {data.nodes.length} axioms • {data.edges.length} dependencies
            </p>
          </div>
          {onClose && (
            <button
              onClick={onClose}
              className="px-4 py-2 bg-muted hover:bg-muted/80 text-foreground text-sm font-medium transition-colors"
            >
              Close
            </button>
          )}
        </div>

        {/* Graph */}
        <div className="flex-1 p-4">
          <KnowledgeGraph
            data={data}
            selectedNodeId={selectedNodeId}
            onNodeClick={onNodeClick}
            width={1200}
            height={800}
            className="w-full h-full"
          />
        </div>

        {/* Instructions */}
        <div className="px-6 py-3 border-t border-border bg-card">
          <div className="flex items-center gap-6 text-xs text-muted-foreground">
            <span>🖱️ Drag to pan</span>
            <span>🔍 Scroll to zoom</span>
            <span>👆 Click nodes to navigate</span>
            <span>🔗 Solid lines = enables</span>
            <span>- - Dashed lines = depends</span>
          </div>
        </div>
      </div>
    </div>
  );
}
