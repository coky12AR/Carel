// Config de Tailwind (misma que tenían las páginas con el CDN).
// Recompilar: ver tools/4-build-css.sh
module.exports = {
  darkMode: 'class',
  content: [require('path').join(__dirname, '../*.html'), require('path').join(__dirname, '../js/*.js'), require('path').join(__dirname, '../catalogo/**/*.html'), require('path').join(__dirname, '../producto/**/*.html')],
  theme: { extend: {
    colors: {
      'border-subtle': '#E5E7EB', primary: '#0B1528', 'primary-light': '#1E293B',
      secondary: '#E05315', 'secondary-hover': '#C8430B', 'surface-technical': '#F8FAFC',
      'text-muted': '#64748B', 'fischer-red': '#D32F2F', 'py-blue': '#0F52BA'
    },
    fontFamily: { sans: ['Inter', 'sans-serif'], mono: ['JetBrains Mono', 'monospace'] }
  } },
  plugins: [require('@tailwindcss/forms'), require('@tailwindcss/container-queries')]
};
