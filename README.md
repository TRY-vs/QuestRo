# QUESTRO

إضافة متصفح (Manifest V3) بتساعد في إكمال مهام Discord Quests بعد قبولها، حسب وصف الإضافة في `ext/manifest.json`. النسخة الحالية: **2.9.3**.

A Manifest V3 browser extension that assists in completing Discord Quests when accepted, per the description in `ext/manifest.json`. Current version: **2.9.3**.

## المطورون الأساسيون / Main Developers

<table>
  <tr>
    <td align="center">
      <img src="docs/images/mazen-profile.jpg" alt="Mazen" width="220" /><br />
      <a href="https://github.com/TRY-vs"><strong>@TRY-vs</strong></a> — Mazen
    </td>
    <td align="center">
      <img src="docs/images/lnmx-profile.jpg" alt="lnmx7" width="220" /><br />
      <a href="https://github.com/lnmx7"><strong>@lnmx7</strong></a>
    </td>
  </tr>
</table>

## لقطة من الواجهة / Screenshot

![QUESTRO UI](docs/images/questro-ui.png)

## التثبيت / Install

1. افتح صفحة الإضافات في المتصفح (`chrome://extensions`).
2. فعّل **Developer mode / وضع المطور**.
3. اختار **Load unpacked / تحميل إضافة غير مضغوطة** وحدد فولدر `ext/` من الريبو ده.

1. Open your browser's extensions page (`chrome://extensions`).
2. Enable **Developer mode**.
3. Choose **Load unpacked** and select the `ext/` folder from this repository.

## ملحوظات / Notes

- فولدر `ext/` هو جذر الإضافة وفيه `manifest.json`.
- ملفات النشر والاسترداد موجودة في جذر الريبو: `README_DEPLOY.md` و`RECOVERY_README.txt` و`VERIFY_INTEGRITY.py` و`RESTORE_FROM_ORIGINAL.py`.
- حقوق النشر محفوظة لأصحابها، شوف `ext/COPYRIGHT.txt`.

- The `ext/` folder is the extension root and contains `manifest.json`.
- Deploy/recovery helpers live at the repo root: `README_DEPLOY.md`, `RECOVERY_README.txt`, `VERIFY_INTEGRITY.py`, `RESTORE_FROM_ORIGINAL.py`.
- Copyright is reserved by its holders; see `ext/COPYRIGHT.txt`.

# Powered by Oss