// Base test for every boba testbench. Starts the sequence a test names, and prints the
// TEST PASSED / TEST FAILED line dvsim looks for.
package base_test_pkg;
  import uvm_pkg::*;
  `include "uvm_macros.svh"

  class base_test extends uvm_test;
    `uvm_component_utils(base_test)

    function new(string name, uvm_component parent);
      super.new(name, parent);
    endfunction

    // Make the sequence named by +UVM_TEST_SEQ=<name>. dvsim passes each test's uvm_test_seq
    // that way, so one test class can run any of a testbench's sequences.
    function uvm_sequence_base create_test_seq();
      string            name;
      uvm_object        obj;
      uvm_sequence_base seq;
      if (!$value$plusargs("UVM_TEST_SEQ=%s", name) || name == "")
        `uvm_fatal("TEST", "no sequence to run: set uvm_test_seq for this test in its _sim_cfg.hjson")
      obj = uvm_factory::get().create_object_by_name(name, get_full_name(), name);
      if (obj == null || !$cast(seq, obj))
        `uvm_fatal("TEST", $sformatf("%s isn't a sequence registered with the factory", name))
      return seq;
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
