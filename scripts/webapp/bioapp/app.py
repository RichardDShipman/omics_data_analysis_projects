from flask import Flask, render_template, request
from Bio.Seq import Seq
import seqtools

#################################################################
#
# This is my fantastic Bioinformatics Web Application
#
#################################################################


# My app
app = Flask(__name__)


@app.route("/")
def main():
    return render_template("index.html")

@app.route("/motif_input.html")
def motif_input():
    return render_template("motif_input.html")

@app.route("/motif_results.html", methods=["POST"])
def motif_results():
    input_seq = seqtools.clean(request.form["input_seq"])
    motif_seq = seqtools.clean(request.form["motif_seq"])
    input_text = seqtools.chunks(input_seq, 120)
    motif_text = seqtools.chunks(motif_seq, 120)
    if motif_seq in input_seq:
        out_text = "The sequence DOES contain the motif"
    else:
        out_text = "The sequence does NOT contain the motif"
    return render_template("motif_results.html", **locals())

@app.route("/transform_input.html")
def transform_input():
    return render_template("transform_input.html")

@app.route("/transform_results.html", methods=["POST"])
def transform_results():
    input_seq = seqtools.clean(request.form["input_seq"])
    transform = request.form["transform"]
    input_seq = Seq(input_seq)
    if transform == "translate":
        output_seq = seqtools.cutseq(input_seq).translate()
    elif transform == "transcribe":
        output_seq = input_seq.transcribe()
    elif transform == "complement":
        output_seq = input_seq.complement()
    elif transform == "reverse_complement":
        output_seq = input_seq.reverse_complement()
    output_text = seqtools.chunks(output_seq, 120)
    input_text = seqtools.chunks(input_seq, 120)
    return render_template("transform_results.html", **locals())

@app.route("/compute_gc_input.html")
def compute_gc_input():
    return render_template("compute_gc_input.html")

@app.route("/compute_gc_results.html", methods=["POST"])
def compute_gc_results():
    input_seq = seqtools.clean(request.form["input_seq"])
    seq = Seq(input_seq)
    num_g = seq.count("G")
    num_c = seq.count("C")
    length = len(seq)
    gc_content = (num_g + num_c) / length * 100
    input_text = seqtools.chunks(seq, 120)
    return render_template(
        "compute_gc_results.html", 
        input_text=input_text, 
        gc_content=gc_content 
    )

# Start the app (let's keep debug=True when building the app)
app.run(debug=True)
