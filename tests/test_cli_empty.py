from calcapp.cli import repl

def test_repl_empty_line_no_output():
    inputs = ["", "exit"]  # empty line -> msg == "" -> no print branch
    outputs = []

    def fake_input(_):
        return inputs.pop(0)

    def fake_print(msg):
        outputs.append(msg)

    repl(input_fn=fake_input, output_fn=fake_print)

    # On empty input, nothing should be printed; then 'exit' ends the loop.
    assert outputs == []
