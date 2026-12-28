// Random stretches of reset, counting and pausing, including reset in the middle of counting.
// Each seed gives a different mix, so nightly runs this one on many seeds.
class counter_random_seq extends counter_base_seq;
  `uvm_object_utils(counter_random_seq)

  rand int unsigned n_items;
  constraint c_n_items { n_items inside {[20:60]}; }

  function new(string name = "counter_random_seq");
    super.new(name);
  endfunction

  task body();
    counter_item it;
    send(.rst_n(0), .en(0), .cycles(2));
    repeat (n_items) begin
      it = counter_item::type_id::create("it");
      start_item(it);
      if (!it.randomize() with { cycles <= 40; })
        `uvm_fatal("SEQ", "randomize failed")
      finish_item(it);
    end
  endtask
endclass
