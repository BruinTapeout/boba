// Shared by every counter sequence. A sequence decides what happens and never touches pins.
class counter_base_seq extends uvm_sequence #(counter_item);
  `uvm_object_utils(counter_base_seq)

  function new(string name = "counter_base_seq");
    super.new(name);
  endfunction

  // Hold rst_n and en at these values for this many cycles.
  protected task send(bit rst_n, bit en, int unsigned cycles);
    counter_item it = counter_item::type_id::create("it");
    start_item(it);
    it.rst_n  = rst_n;
    it.en     = en;
    it.cycles = cycles;
    finish_item(it);
  endtask
endclass
