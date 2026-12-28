// One request to the driver: hold rst_n and en for some number of cycles. The monitor reuses
// this class for what it sees each cycle, filling in q.
class counter_item extends uvm_sequence_item;
  rand bit          rst_n;
  rand bit          en;
  rand int unsigned cycles;
  bit [7:0]         q;  // seen by the monitor; never randomized

  // Legal values: always on.
  constraint c_cycles { cycles inside {[1:300]}; }
  // Bias: mostly out of reset, so the counter gets somewhere. A sequence can turn this off.
  constraint c_mostly_running { rst_n dist {1 := 9, 0 := 1}; }

  `uvm_object_utils_begin(counter_item)
    `uvm_field_int(rst_n,  UVM_ALL_ON)
    `uvm_field_int(en,     UVM_ALL_ON)
    `uvm_field_int(cycles, UVM_ALL_ON)
    `uvm_field_int(q,      UVM_ALL_ON)
  `uvm_object_utils_end

  function new(string name = "counter_item");
    super.new(name);
  endfunction
endclass
