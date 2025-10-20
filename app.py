from flask import Flask, render_template

app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/about')
def about():
    return render_template('about.html')


@app.route('/error/404')
def error_404():
    return render_template('404.html')


@app.route('/contact')
def contact():
    return render_template('contact.html')


@app.route('/feature')
def feature():
    return render_template('feature.html')


@app.route('/gallery')
def gallery():
    return render_template('gallery.html')


@app.route('/product')
def product():
    return render_template('product.html')

@app.route('/service')
def service():
    return render_template('service.html')


@app.route('/team')
def team():
    return render_template('team.html')


@app.route('/testimonial')
def testimonial():
    return render_template('testimonial.html')

if __name__ == "__main__":
    app.run(debug=True)