// Top of the example testbench: a clock, the DUT, its pins, and run_test().
module tb;
  import uvm_pkg::*;
  import example_pkg::*;

  logic clk = 1'b0;
  always #5 clk = ~clk;

  counter_if cif (.clk(clk));
  counter dut (.clk(clk), .rst_n(cif.rst_n), .en(cif.en), .q(cif.q));

  initial begin
    uvm_config_db#(virtual counter_if)::set(null, "*", "vif", cif);
    run_test();
  end
endmodule
