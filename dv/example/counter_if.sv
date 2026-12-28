// The pins between the counter and the testbench. The driver writes them through drv_cb and
// the monitor reads them through mon_cb, so both act on clock edges and never race the DUT.
interface counter_if (input logic clk);
  logic       rst_n;
  logic       en;
  logic [7:0] q;

  clocking drv_cb @(posedge clk);
    output rst_n, en;
  endclocking

  clocking mon_cb @(posedge clk);
    input rst_n, en, q;
  endclocking
endinterface
