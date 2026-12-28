// Reset, then count for a random stretch.
class counter_count_seq extends counter_base_seq;
  `uvm_object_utils(counter_count_seq)

  function new(string name = "counter_count_seq");
    super.new(name);
  endfunction

  task body();
    int unsigned n;
    if (!std::randomize(n) with { n inside {[10:100]}; })
      `uvm_fatal("SEQ", "randomize failed")
    send(.rst_n(0), .en(0), .cycles(2));
    send(.rst_n(1), .en(1), .cycles(n));
  endtask
endclass
