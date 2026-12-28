// Count past 255, so q wraps to 0.
class counter_wrap_seq extends counter_base_seq;
  `uvm_object_utils(counter_wrap_seq)

  function new(string name = "counter_wrap_seq");
    super.new(name);
  endfunction

  task body();
    send(.rst_n(0), .en(0), .cycles(2));
    send(.rst_n(1), .en(1), .cycles(300));
  endtask
endclass
