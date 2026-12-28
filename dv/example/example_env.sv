// The whole testbench above the pins: the agent, and the scoreboard it reports to.
class example_env extends uvm_env;
  `uvm_component_utils(example_env)

  counter_agent      agent;
  counter_scoreboard scb;

  function new(string name, uvm_component parent);
    super.new(name, parent);
  endfunction

  function void build_phase(uvm_phase phase);
    super.build_phase(phase);
    agent = counter_agent::type_id::create("agent", this);
    scb   = counter_scoreboard::type_id::create("scb", this);
  endfunction

  function void connect_phase(uvm_phase phase);
    agent.mon.ap.connect(scb.item_imp);
  endfunction
endclass
