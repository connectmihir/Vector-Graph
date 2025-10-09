# import matplotlib.pyplot as plt

# # Take input for Vector 1
# v1x = float(input("Enter X component of Vector 1: "))
# v1y = float(input("Enter Y component of Vector 1: "))

# # Take input for Vector 2
# v2x = float(input("Enter X component of Vector 2: "))
# v2y = float(input("Enter Y component of Vector 2: "))

# # Plot the vectors
# plt.figure()
# plt.quiver(0, 0, v1x, v1y, angles='xy', scale_units='xy', scale=1, color='r', label='Vector 1')
# plt.quiver(0, 0, v2x, v2y, angles='xy', scale_units='xy', scale=1, color='b', label='Vector 2')
# plt.xlim(0, 10)
# plt.ylim(0, 10)
# plt.grid(True)
# plt.legend()
# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.title('Vector Plot')

# plt.show()


from flask import Flask, render_template, request, send_file
import matplotlib.pyplot as plt
import io
import base64

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    plot_url = None

    if request.method == 'POST':
        # Get vector inputs
        v1x = float(request.form['v1x'])
        v1y = float(request.form['v1y'])
        v2x = float(request.form['v2x'])
        v2y = float(request.form['v2y'])

        # Create plot
        plt.figure()
        plt.quiver(0, 0, v1x, v1y, angles='xy', scale_units='xy', scale=1, color='r', label='Vector 1')
        plt.quiver(0, 0, v2x, v2y, angles='xy', scale_units='xy', scale=1, color='b', label='Vector 2')
        plt.xlim(-10, 10)
        plt.ylim(-10, 10)
        plt.grid(True)
        plt.legend()
        plt.xlabel('X-axis')
        plt.ylabel('Y-axis')
        plt.title('Vector Plot')

        # Save to memory
        buf = io.BytesIO()
        plt.savefig(buf, format='png')
        buf.seek(0)
        plot_url = base64.b64encode(buf.getvalue()).decode('utf8')
        plt.close()

    return render_template('index.html', plot_url=plot_url)

if __name__ == '__main__':
    app.run(debug=True)
