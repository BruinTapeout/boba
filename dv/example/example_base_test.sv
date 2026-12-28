// The one test class every example test runs. It builds the env, then starts the sequence
// that the test's uvm_test_seq names in example_sim_cfg.hjson.
class example_base_test extends base_test;
  `uvm_component_utils(example_base_test)

  example_env env;

  function new(string name, uvm_component parent);
    super.new(name, parent);
  endfunction

  function void build_phase(uvm_phase phase);
    super.build_phase(phase);
    env = example_env::type_id::create("env", this);
  endfunction

  task run_phase(uvm_phase phase);
    uvm_sequence_base seq = create_test_seq();
    phase.raise_objection(this);
    seq.start(env.agent.sqr);
    phase.drop_objection(this);
  endtask
endclass
