// Reset, then sit idle: q must stay 0 while en is low.
class counter_reset_seq extends counter_base_seq;
  `uvm_object_utils(counter_reset_seq)

  function new(string name = "counter_reset_seq");
    super.new(name);
  endfunction

  task body();
    send(.rst_n(0), .en(0), .cycles(5));
    send(.rst_n(1), .en(0), .cycles(5));
  endtask
endclass
