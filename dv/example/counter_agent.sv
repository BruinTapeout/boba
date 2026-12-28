// Groups everything that talks to the counter's pins: the sequencer feeds items to the
// driver, and the monitor reports what happened.
class counter_agent extends uvm_agent;
  `uvm_component_utils(counter_agent)

  uvm_sequencer #(counter_item) sqr;
  counter_driver                drv;
  counter_monitor               mon;

  function new(string name, uvm_component parent);
    super.new(name, parent);
  endfunction

  function void build_phase(uvm_phase phase);
    super.build_phase(phase);
    sqr = uvm_sequencer#(counter_item)::type_id::create("sqr", this);
    drv = counter_driver::type_id::create("drv", this);
    mon = counter_monitor::type_id::create("mon", this);
  endfunction

  function void connect_phase(uvm_phase phase);
    drv.seq_item_port.connect(sqr.seq_item_export);
  endfunction
endclass
