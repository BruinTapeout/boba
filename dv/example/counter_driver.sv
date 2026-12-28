// Turns each item from the sequencer into pin activity. It only drives; it never checks.
class counter_driver extends uvm_driver #(counter_item);
  `uvm_component_utils(counter_driver)

  virtual counter_if vif;

  function new(string name, uvm_component parent);
    super.new(name, parent);
  endfunction

  function void build_phase(uvm_phase phase);
    super.build_phase(phase);
    if (!uvm_config_db#(virtual counter_if)::get(this, "", "vif", vif))
      `uvm_fatal("CFG", "no counter_if in the config db")
  endfunction

  task run_phase(uvm_phase phase);
    // Hold the counter in reset until the first item arrives.
    vif.drv_cb.rst_n <= 1'b0;
    vif.drv_cb.en    <= 1'b0;
    forever begin
      seq_item_port.get_next_item(req);
      repeat (req.cycles) begin
        vif.drv_cb.rst_n <= req.rst_n;
        vif.drv_cb.en    <= req.en;
        @(vif.drv_cb);
      end
      seq_item_port.item_done();
    end
  endtask
endclass
