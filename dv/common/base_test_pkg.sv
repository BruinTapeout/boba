// Base test for every boba testbench. Prints the TEST PASSED / TEST FAILED line dvsim looks for.
package base_test_pkg;
  import uvm_pkg::*;
  `include "uvm_macros.svh"

  class base_test extends uvm_test;
    `uvm_component_utils(base_test)

    function new(string name, uvm_component parent);
      super.new(name, parent);
    endfunction

    // A subclass that overrides report_phase must call super.report_phase.
    function void report_phase(uvm_phase phase);
      uvm_report_server rs = uvm_report_server::get_server();
      super.report_phase(phase);
      if (rs.get_severity_count(UVM_ERROR) + rs.get_severity_count(UVM_FATAL) == 0)
        $display("TEST PASSED");
      else
        $display("TEST FAILED");
    endfunction
  endclass
endpackage
