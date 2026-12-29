/**
 * Cổng ghi bảng "Kết quả chấm thi thử vào 10 – Lần 1".
 * Dán vào: mở bảng → Tiện ích mở rộng → Apps Script → xoá code mẫu → dán file này.
 * Cài mật khẩu: ⚙ Cài đặt dự án → Thuộc tính tập lệnh → thêm SECRET = (chuỗi giống SHEETS_SECRET trên Vercel).
 * Triển khai: Triển khai → Tùy chọn triển khai mới → Loại: Ứng dụng web
 *   Thực thi với tư cách: Tôi · Người có quyền truy cập: Bất kỳ ai → Triển khai → chép URL /exec.
 * Không ai gọi được nếu không có SECRET; bảng vẫn chỉ người được chia sẻ mới mở được.
 */
var TAB = 'Ket qua';
var NCOL = 29; // 28 cột cho người đọc + 1 cột dữ liệu máy đọc

function doPost(e) {
  var body;
  try { body = JSON.parse(e.postData.contents); } catch (err) { return out({ ok: false, error: 'bad_json' }); }
  var secret = PropertiesService.getScriptProperties().getProperty('SECRET');
  if (!secret || body.secret !== secret) return out({ ok: false, error: 'forbidden' });

  var sh = SpreadsheetApp.getActiveSpreadsheet().getSheetByName(TAB);
  if (!sh) return out({ ok: false, error: 'no_tab' });
  if (sh.getRange(1, NCOL).getValue() === '') sh.getRange(1, NCOL).setValue('Dữ liệu (máy đọc)');

  if (body.action === 'list') {
    var n = sh.getLastRow() - 1;
    if (n < 1) return out({ ok: true, rows: [] });
    var v = sh.getRange(2, 1, n, NCOL).getValues();
    return out({ ok: true, rows: v.map(function (r) { return r[NCOL - 1]; }).filter(String) });
  }

  if (body.action === 'upsert') {
    var row = body.row;
    if (!row || row.length !== NCOL || !row[0]) return out({ ok: false, error: 'bad_row' });
    var lock = LockService.getScriptLock();
    lock.waitLock(20000);
    try {
      var last = sh.getLastRow();
      var ids = last > 1 ? sh.getRange(2, 1, last - 1, 1).getValues() : [];
      var at = -1;
      for (var i = 0; i < ids.length; i++) if (ids[i][0] === row[0]) { at = i + 2; break; }
      if (at < 0) at = last + 1;
      sh.getRange(at, 1, 1, NCOL).setValues([row]);
      return out({ ok: true, row: at });
    } finally {
      lock.releaseLock();
    }
  }
  return out({ ok: false, error: 'bad_action' });
}

function out(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}
