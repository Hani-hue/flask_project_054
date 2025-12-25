from flask import Flask, render_template, request

app = Flask(__name__)

# Route utama yang mendukung method GET dan POST
@app.route('/', methods=['GET', 'POST'])
def index():
    pesan_hasil = ""
    if request.method == 'POST':
        # Mengambil data dari TextField yang bernama 'input_data'
        data_dari_user = request.form.get('input_data')
        pesan_hasil = f"Data '{data_dari_user}' berhasil diterima via POST!"
    
    return render_template('index.html', hasil=pesan_hasil)

if __name__ == '__main__':
    app.run(debug=True)