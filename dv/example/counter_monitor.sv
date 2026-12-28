// Samples the pins every cycle and sends what it saw to the scoreboard. It never drives.
class counter_monitor extends uvm_monitor;
  `uvm_component_utils(counter_monitor)

  virtual counter_if vif;
  uvm_analysis_port #(counter_item) ap;

  function new(string name, uvm_component parent);
    super.new(name, parent);
    ap = new("ap", this);
  endfunction

  function void build_phase(uvm_phase phase);
    super.build_phase(phase);
    if (!uvm_config_db#(virtual counter_if)::get(this, "", "vif", vif))
      `uvm_fatal("CFG", "no counter_if in the config db")
  endfunction

  task run_phase(uvm_phase phase);
    counter_item seen;
    forever begin
      @(vif.mon_cb);
      // Before the driver's first edge, reset is still unknown: nothing to check yet.
      if ($isunknown(vif.mon_cb.rst_n)) continue;
      seen       = counter_item::type_id::create("seen");
      seen.rst_n = vif.mon_cb.rst_n;
      seen.en    = vif.mon_cb.en;
      seen.q     = vif.mon_cb.q;
      ap.write(seen);
    end
  endtask
endclass
