#!/usr/bin/env sh
set -eu

NM_DIR="${1:-node_modules}"
STATIC_DIR="${2:-profiles/static}"
VENDOR_DIR="${STATIC_DIR}/vendor"

mkdir -p "$VENDOR_DIR"

cp -f "${NM_DIR}/dropzone/dist/dropzone-min.js" "${STATIC_DIR}/dropzone.js"
cp -f "${NM_DIR}/jquery/dist/jquery.min.js" "${VENDOR_DIR}/jquery.min.js"
cp -f "${NM_DIR}/bootstrap/dist/css/bootstrap.min.css" "${VENDOR_DIR}/bootstrap.min.css"
cp -f "${NM_DIR}/bootstrap/dist/js/bootstrap.bundle.min.js" "${VENDOR_DIR}/bootstrap.bundle.min.js"
cp -f "${NM_DIR}/pdfmake/build/pdfmake.min.js" "${VENDOR_DIR}/pdfmake.min.js"
cp -f "${NM_DIR}/pdfmake/build/vfs_fonts.js" "${VENDOR_DIR}/vfs_fonts.js"
cp -f "${NM_DIR}/swagger-ui-dist/swagger-ui-bundle.js" "${VENDOR_DIR}/swagger-ui-bundle.js"
cp -f "${NM_DIR}/swagger-ui-dist/swagger-ui.css" "${VENDOR_DIR}/swagger-ui.css"
cp -f "${NM_DIR}/mark.js/dist/mark.min.js" "${VENDOR_DIR}/mark.min.js"

cat "${NM_DIR}/datatables.net-bs5/css/dataTables.bootstrap5.min.css" > "${VENDOR_DIR}/datatables.min.css"
cat \
  "${NM_DIR}/datatables.net/js/dataTables.min.js" \
  "${NM_DIR}/datatables.net-bs5/js/dataTables.bootstrap5.min.js" \
  "${NM_DIR}/datatables.net-buttons/js/dataTables.buttons.min.js" \
  "${NM_DIR}/datatables.net-buttons-bs5/js/buttons.bootstrap5.min.js" \
  "${NM_DIR}/datatables.net-buttons/js/buttons.html5.min.js" \
  > "${VENDOR_DIR}/datatables.min.js"
