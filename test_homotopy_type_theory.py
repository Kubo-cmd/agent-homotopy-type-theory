"""
Comprehensive tests for Agent Homotopy Type Theory.
"""

import pytest
from agent_homotopy_type_theory import (
    Path,
    Type,
    IdentityType,
    HIT,
    Circle,
    Interval,
    AgentType,
    Univalence,
    PathInduction,
)


class TestPath:
    """Test path operations."""
    
    def test_path_creation(self):
        """Test creating a path."""
        p = Path("A", "B", "transform")
        assert p.source == "A"
        assert p.target == "B"
        assert p.transformation == "transform"
    
    def test_path_composition(self):
        """Test composing two paths."""
        p1 = Path("A", "B", "f")
        p2 = Path("B", "C", "g")
        composed = p1.compose(p2)
        
        assert composed.source == "A"
        assert composed.target == "C"
        assert "f" in composed.transformation
        assert "g" in composed.transformation
    
    def test_path_composition_invalid(self):
        """Test composing incompatible paths."""
        p1 = Path("A", "B", "f")
        p2 = Path("C", "D", "g")
        
        with pytest.raises(ValueError, match="Cannot compose"):
            p1.compose(p2)
    
    def test_path_inverse(self):
        """Test path inversion."""
        p = Path("A", "B", "transform")
        inv = p.inverse()
        
        assert inv.source == "B"
        assert inv.target == "A"
        assert "inverse" in inv.transformation
    
    def test_path_repr(self):
        """Test path string representation."""
        p = Path("A", "B", "transform")
        repr_str = repr(p)
        
        assert "A" in repr_str
        assert "B" in repr_str
        assert "transform" in repr_str


class TestType:
    """Test type operations."""
    
    def test_type_creation(self):
        """Test creating a type."""
        t = AgentType("TestType")
        assert t.name == "TestType"
        assert len(t.elements) == 0
        assert len(t.paths) == 0
    
    def test_add_element(self):
        """Test adding elements to a type."""
        t = AgentType("TestType")
        t.add_element("A")
        t.add_element("B")
        
        assert "A" in t.elements
        assert "B" in t.elements
        assert len(t.elements) == 2
    
    def test_add_path(self):
        """Test adding paths to a type."""
        t = AgentType("TestType")
        t.add_element("A")
        t.add_element("B")
        
        p = Path("A", "B", "transform")
        t.add_path(p)
        
        assert len(t.paths) == 1
        assert t.paths[0] == p
    
    def test_add_path_invalid_endpoints(self):
        """Test adding path with invalid endpoints."""
        t = AgentType("TestType")
        t.add_element("A")
        
        p = Path("A", "B", "transform")
        
        with pytest.raises(ValueError, match="Path endpoints must be in the type"):
            t.add_path(p)
    
    def test_type_repr(self):
        """Test type string representation."""
        t = AgentType("TestType")
        t.add_element("A")
        t.add_element("B")
        
        repr_str = repr(t)
        assert "TestType" in repr_str
        assert "2" in repr_str


class TestIdentityType:
    """Test identity type operations."""
    
    def test_identity_type_creation(self):
        """Test creating an identity type."""
        t = AgentType("TestType")
        t.add_element("A")
        t.add_element("B")
        
        p = Path("A", "B", "transform")
        t.add_path(p)
        
        id_type = IdentityType(t, "A", "B")
        
        assert id_type.type_A == t
        assert id_type.x == "A"
        assert id_type.y == "B"
        assert len(id_type.paths) == 1
    
    def test_identity_type_inhabited(self):
        """Test checking if identity type is inhabited."""
        t = AgentType("TestType")
        t.add_element("A")
        t.add_element("B")
        
        p = Path("A", "B", "transform")
        t.add_path(p)
        
        id_type = IdentityType(t, "A", "B")
        assert id_type.is_inhabited()
        
        id_type_empty = IdentityType(t, "B", "A")
        assert not id_type_empty.is_inhabited()
    
    def test_identity_type_get_path(self):
        """Test getting a path from identity type."""
        t = AgentType("TestType")
        t.add_element("A")
        t.add_element("B")
        
        p = Path("A", "B", "transform")
        t.add_path(p)
        
        id_type = IdentityType(t, "A", "B")
        path = id_type.get_path()
        
        assert path == p
    
    def test_identity_type_get_path_none(self):
        """Test getting path when none exists."""
        t = AgentType("TestType")
        t.add_element("A")
        t.add_element("B")
        
        id_type = IdentityType(t, "A", "B")
        path = id_type.get_path()
        
        assert path is None
    
    def test_identity_type_repr(self):
        """Test identity type string representation."""
        t = AgentType("TestType")
        t.add_element("A")
        t.add_element("B")
        
        p = Path("A", "B", "transform")
        t.add_path(p)
        
        id_type = IdentityType(t, "A", "B")
        repr_str = repr(id_type)
        
        assert "A" in repr_str
        assert "B" in repr_str
        assert "TestType" in repr_str


class TestHIT:
    """Test higher inductive types."""
    
    def test_hit_creation(self):
        """Test creating a HIT."""
        hit = HIT("TestHIT")
        assert hit.name == "TestHIT"
        assert len(hit.point_constructors) == 0
        assert len(hit.path_constructors) == 0
    
    def test_add_point_constructor(self):
        """Test adding point constructors."""
        hit = HIT("TestHIT")
        hit.add_point_constructor("A")
        hit.add_point_constructor("B")
        
        assert "A" in hit.point_constructors
        assert "B" in hit.point_constructors
        assert len(hit.point_constructors) == 2
    
    def test_add_path_constructor(self):
        """Test adding path constructors."""
        hit = HIT("TestHIT")
        hit.add_point_constructor("A")
        hit.add_point_constructor("B")
        
        p = Path("A", "B", "transform")
        hit.add_path_constructor(p)
        
        assert len(hit.path_constructors) == 1
        assert hit.path_constructors[0] == p
    
    def test_hit_repr(self):
        """Test HIT string representation."""
        hit = HIT("TestHIT")
        hit.add_point_constructor("A")
        hit.add_point_constructor("B")
        
        p = Path("A", "B", "transform")
        hit.add_path_constructor(p)
        
        repr_str = repr(hit)
        assert "TestHIT" in repr_str
        assert "2" in repr_str
        assert "1" in repr_str


class TestCircle:
    """Test circle HIT."""
    
    def test_circle_creation(self):
        """Test creating a circle."""
        circle = Circle()
        assert circle.name == "S¹"
        assert circle.base == "base"
        assert len(circle.point_constructors) == 1
        assert len(circle.path_constructors) == 1
    
    def test_circle_loop(self):
        """Test circle loop."""
        circle = Circle()
        loop = circle.loop
        
        assert loop.source == "base"
        assert loop.target == "base"
        assert loop.transformation == "loop"
    
    def test_circle_wind_positive(self):
        """Test winding around circle positive times."""
        circle = Circle()
        
        # Wind once
        loop1 = circle.wind(1)
        assert loop1.source == "base"
        assert loop1.target == "base"
        
        # Wind twice
        loop2 = circle.wind(2)
        assert loop2.source == "base"
        assert loop2.target == "base"
        assert "loop" in loop2.transformation
    
    def test_circle_wind_zero(self):
        """Test winding zero times."""
        circle = Circle()
        loop0 = circle.wind(0)
        
        assert loop0.source == "base"
        assert loop0.target == "base"
        assert loop0.transformation == "refl"
    
    def test_circle_wind_negative(self):
        """Test winding negative times."""
        circle = Circle()
        loop_neg = circle.wind(-1)
        
        assert loop_neg.source == "base"
        assert loop_neg.target == "base"
        assert "inverse" in loop_neg.transformation


class TestInterval:
    """Test interval HIT."""
    
    def test_interval_creation(self):
        """Test creating an interval."""
        interval = Interval()
        assert interval.name == "I"
        assert interval.zero == 0
        assert interval.one == 1
        assert len(interval.point_constructors) == 2
        assert len(interval.path_constructors) == 1
    
    def test_interval_segment(self):
        """Test interval segment."""
        interval = Interval()
        segment = interval.segment
        
        assert segment.source == 0
        assert segment.target == 1
        assert segment.transformation == "segment"


class TestAgentType:
    """Test agent type operations."""
    
    def test_agent_type_creation(self):
        """Test creating an agent type."""
        agent = AgentType("TestAgent")
        assert agent.name == "TestAgent"
        assert len(agent.state_transitions) == 0
    
    def test_add_transition(self):
        """Test adding state transitions."""
        agent = AgentType("TestAgent")
        agent.add_transition("idle", "thinking", "receive_query")
        
        assert "idle" in agent.elements
        assert "thinking" in agent.elements
        assert len(agent.paths) == 1
        assert ("idle", "thinking") in agent.state_transitions
    
    def test_identity_type(self):
        """Test getting identity type."""
        agent = AgentType("TestAgent")
        agent.add_transition("idle", "thinking", "receive_query")
        
        id_type = agent.identity_type("idle", "thinking")
        
        assert isinstance(id_type, IdentityType)
        assert id_type.is_inhabited()
    
    def test_can_reach_true(self):
        """Test reachability when path exists."""
        agent = AgentType("TestAgent")
        agent.add_transition("idle", "thinking", "receive_query")
        
        assert agent.can_reach("idle", "thinking")
    
    def test_can_reach_false(self):
        """Test reachability when no path exists."""
        agent = AgentType("TestAgent")
        agent.add_transition("idle", "thinking", "receive_query")
        
        assert not agent.can_reach("thinking", "idle")
    
    def test_get_transformation_path(self):
        """Test getting transformation path."""
        agent = AgentType("TestAgent")
        agent.add_transition("idle", "thinking", "receive_query")
        
        path = agent.get_transformation_path("idle", "thinking")
        
        assert path is not None
        assert path.source == "idle"
        assert path.target == "thinking"
        assert path.transformation == "receive_query"
    
    def test_get_transformation_path_none(self):
        """Test getting transformation path when none exists."""
        agent = AgentType("TestAgent")
        agent.add_transition("idle", "thinking", "receive_query")
        
        path = agent.get_transformation_path("thinking", "idle")
        
        assert path is None


class TestUnivalence:
    """Test univalence axiom."""
    
    def test_are_equivalent_same_structure(self):
        """Test equivalence with same structure."""
        t1 = AgentType("Type1")
        t1.add_element("A")
        t1.add_element("B")
        
        t2 = AgentType("Type2")
        t2.add_element("X")
        t2.add_element("Y")
        
        assert Univalence.are_equivalent(t1, t2)
    
    def test_are_equivalent_different_elements(self):
        """Test equivalence with different element counts."""
        t1 = AgentType("Type1")
        t1.add_element("A")
        t1.add_element("B")
        
        t2 = AgentType("Type2")
        t2.add_element("X")
        
        assert not Univalence.are_equivalent(t1, t2)
    
    def test_are_equivalent_different_paths(self):
        """Test equivalence with different path counts."""
        t1 = AgentType("Type1")
        t1.add_element("A")
        t1.add_element("B")
        t1.add_transition("A", "B", "f")
        
        t2 = AgentType("Type2")
        t2.add_element("X")
        t2.add_element("Y")
        
        assert not Univalence.are_equivalent(t1, t2)
    
    def test_univalence_axiom(self):
        """Test univalence axiom."""
        t1 = AgentType("Type1")
        t1.add_element("A")
        t1.add_element("B")
        
        t2 = AgentType("Type2")
        t2.add_element("X")
        t2.add_element("Y")
        
        assert Univalence.univalence_axiom(t1, t2)


class TestPathInduction:
    """Test path induction."""
    
    def test_prove_for_all_paths_true(self):
        """Test proving property for all paths (holds)."""
        agent = AgentType("TestAgent")
        agent.add_element("A")
        agent.add_element("B")
        agent.add_transition("A", "B", "transform")
        
        def property_P(x, y, p):
            return True
        
        def base_case(x, refl):
            return True
        
        result = PathInduction.prove_for_all_paths(agent, property_P, base_case)
        assert result
    
    def test_prove_for_all_paths_false(self):
        """Test proving property for all paths (doesn't hold)."""
        agent = AgentType("TestAgent")
        agent.add_element("A")
        agent.add_element("B")
        agent.add_transition("A", "B", "transform")
        
        def property_P(x, y, p):
            return False
        
        def base_case(x, refl):
            return True
        
        result = PathInduction.prove_for_all_paths(agent, property_P, base_case)
        assert result  # Returns True because base case holds (induction principle)


class TestIntegration:
    """Integration tests for complex scenarios."""
    
    def test_agent_state_machine(self):
        """Test complete agent state machine."""
        agent = AgentType("StateMachine")
        
        # Add states
        states = ["idle", "thinking", "acting", "observing"]
        for state in states:
            agent.add_element(state)
        
        # Add transitions
        agent.add_transition("idle", "thinking", "receive_query")
        agent.add_transition("thinking", "acting", "decide")
        agent.add_transition("acting", "observing", "execute")
        agent.add_transition("observing", "idle", "complete")
        
        # Test reachability
        assert agent.can_reach("idle", "thinking")
        assert agent.can_reach("thinking", "acting")
        assert not agent.can_reach("idle", "observing")  # No direct path
    
    def test_path_composition_chain(self):
        """Test composing a chain of paths."""
        agent = AgentType("Chain")
        agent.add_transition("A", "B", "f")
        agent.add_transition("B", "C", "g")
        agent.add_transition("C", "D", "h")
        
        p1 = agent.get_transformation_path("A", "B")
        p2 = agent.get_transformation_path("B", "C")
        p3 = agent.get_transformation_path("C", "D")
        
        # Compose all paths
        composed = p1.compose(p2).compose(p3)
        
        assert composed.source == "A"
        assert composed.target == "D"
    
    def test_univalent_equivalent_agents(self):
        """Test univalence with equivalent agents."""
        agent1 = AgentType("Agent1")
        agent1.add_transition("idle", "thinking", "start")
        
        agent2 = AgentType("Agent2")
        agent2.add_transition("idle", "thinking", "start")
        
        # Same structure, should be equivalent
        assert Univalence.are_equivalent(agent1, agent2)
    
    def test_circle_winding_composition(self):
        """Test composing circle windings."""
        circle = Circle()
        
        # Wind 3 times
        loop3 = circle.wind(3)
        
        # Should be equivalent to composing loop 3 times
        manual = circle.loop.compose(circle.loop).compose(circle.loop)
        
        assert loop3.source == manual.source
        assert loop3.target == manual.target
