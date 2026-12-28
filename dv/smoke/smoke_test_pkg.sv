package smoke_test_pkg;
  import uvm_pkg::*;
  import base_test_pkg::*;
  `include "uvm_macros.svh"

  class smoke_test extends base_test;
    `uvm_component_utils(smoke_test)
    virtual counter_if vif;

    function new(string name, uvm_component parent);
      super.new(name, parent);
    endfunction

    function void build_phase(uvm_phase phase);
      super.build_phase(phase);
      if (!uvm_config_db#(virtual counter_if)::get(this, "", "vif", vif))
        `uvm_fatal("CFG", "vif not set")
    endfunction

    task run_phase(uvm_phase phase);
      phase.raise_objection(this);
      vif.rst_n = 0;
      repeat (2) @(negedge vif.clk);
      vif.rst_n = 1;
      repeat (10) @(negedge vif.clk);
      if (vif.q !== 8'd10)
        `uvm_error("SMOKE", $sformatf("q=%0d, expected 10", vif.q))
      phase.drop_objection(this);
    endtask
  endclass
endpackage
