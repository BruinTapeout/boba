// Stand-in DUT for the smoke test. Not part of the chip.
module counter (
  input  logic       clk,
  input  logic       rst_n,
  output logic [7:0] q
);
  always_ff @(posedge clk or negedge rst_n)
    if (!rst_n) q <= '0;
    else        q <= q + 8'd1;
endmodule
