// Predicts q with a model of the counter and compares it with what the monitor saw, every cycle.
class counter_scoreboard extends uvm_scoreboard;
  `uvm_component_utils(counter_scoreboard)

  uvm_analysis_imp #(counter_item, counter_scoreboard) item_imp;
  bit [7:0]    expected;  // the model's q for the next cycle
  int unsigned checked;

  function new(string name, uvm_component parent);
    super.new(name, parent);
    item_imp = new("item_imp", this);
  endfunction

  function void write(counter_item seen);
    if (!seen.rst_n) begin
      if (seen.q !== 8'd0)
        `uvm_error("SCB", $sformatf("q=%0d during reset, expected 0", seen.q))
      expected = 8'd0;
    end else begin
      if (seen.q !== expected)
        `uvm_error("SCB", $sformatf("q=%0d, expected %0d", seen.q, expected))
      if (seen.en) expected = expected + 8'd1;  // wraps from 255 to 0, like the counter
    end
    checked++;
  endfunction

  function void check_phase(uvm_phase phase);
    if (checked == 0) `uvm_error("SCB", "no cycles were checked")
  endfunction

  function void report_phase(uvm_phase phase);
    `uvm_info("SCB", $sformatf("%0d cycles checked", checked), UVM_LOW)
  endfunction
endclass
