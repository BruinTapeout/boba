module tb;
  import uvm_pkg::*;
  import smoke_test_pkg::*;

  logic clk = 0;
  always #5 clk = ~clk;

  counter_if vif (.clk(clk));
  counter dut (.clk(clk), .rst_n(vif.rst_n), .q(vif.q));

  initial begin
    uvm_config_db#(virtual counter_if)::set(null, "*", "vif", vif);
    run_test();
  end
endmodule
