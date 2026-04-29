/** @type {import('tailwindcss').Config} */
module.exports = {
  content: ["./src/**/*.{html,js,css}", "./*.html"],
  theme: {
    extend: {
      colors: {
        'x-black': '#000000',
        'x-dark': '#16181c',
        'x-border': '#2f3336',
        'x-blue': '#1d9bf0',
        'x-blue-hover': '#1a8cd8',
        'x-muted': '#71767b',
        'x-text': '#e7e9ea',
        'x-hover': 'rgba(239,243,244,0.1)',
        'x-hover-light': 'rgba(255,255,255,0.03)',
      },
      fontFamily: {
        sans: ['Inter', '-apple-system', 'BlinkMacSystemFont', 'Segoe UI', 'Roboto', 'Helvetica', 'Arial', 'sans-serif'],
      },
      borderRadius: {
        '2xl': '1rem',
        'xl': '0.75rem',
        '4xl': '2rem',
      },
    },
  },
  plugins: [],
}

