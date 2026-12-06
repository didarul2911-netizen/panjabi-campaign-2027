/**
 * =========================================================================
 * EXIUM MUPS - EID PANJABI CAMPAIGN 2027 (1Q'27)
 * GOOGLE APPS SCRIPT BACKEND (WITH JSONP + DIRECT CORS + ANTI-OVERWRITE GUARD)
 * Single Campaign: Core Doctor Maximization (2 Doctors / Territory)
 * =========================================================================
 */

function getOrCreateSheet(ss) {
  var sheets = ss.getSheets();
  var sheet = ss.getSheetByName("Core Doctor Maximization");

  if (!sheet) {
    if (sheets.length > 0) {
      sheet = sheets[0];
      sheet.setName("Core Doctor Maximization");
    } else {
      sheet = ss.insertSheet("Core Doctor Maximization");
    }
  }
  return sheet;
}

function fixAndRestoreStatusColumn() {
  var ss = SpreadsheetApp.getActiveSpreadsheet();
  var sheet = getOrCreateSheet(ss);

  restoreHeaders();

  var lr = sheet.getLastRow();
  if (lr > 2) {
    var formulas = [];
    for (var r = 3; r <= lr; r++) {
      formulas.push([
        '=IF(AND(G' + r + '<>"",LEN(H' + r + ')=6,I' + r + '<>"",J' + r + '<>"",K' + r + '<>"",LEN(L' + r + ')=6,M' + r + '<>"",N' + r + '<>""), "Complete", IF(OR(G' + r + '<>"",H' + r + '<>"",I' + r + '<>"",J' + r + '<>"",K' + r + '<>"",L' + r + '<>"",M' + r + '<>"",N' + r + '<>""), "In Progress", "Not Started"))'
      ]);
    }
    sheet.getRange(3, 15, lr - 2, 1).setFormulas(formulas)
      .setHorizontalAlignment("center").setVerticalAlignment("middle").setFontWeight("bold");
  }

  try {
    ss.toast("Territory Status column & formulas successfully restored!", "Success", 5);
  } catch (toastErr) {}
}

function restoreHeaders() {
  var ss = SpreadsheetApp.getActiveSpreadsheet();
  var sheet = getOrCreateSheet(ss);

  sheet.getRange("A1:Z1").breakApart();

  var maxCol = sheet.getMaxColumns();
  if (maxCol < 15) {
    sheet.insertColumnsAfter(maxCol, 15 - maxCol);
  } else if (maxCol > 15) {
    sheet.deleteColumns(16, maxCol - 15);
  }

  sheet.getRange("A1:F1").merge().setValue("TERRITORY INFORMATION (EXIUM FIELD FORCE LIST)")
    .setBackground("#1E293B").setFontColor("#FFFFFF").setFontWeight("bold").setHorizontalAlignment("center").setVerticalAlignment("middle");
  sheet.getRange("G1:N1").merge().setValue("CORE DOCTOR MAXIMIZATION (1 PANJABI / DOCTOR - 2 DOCTORS / TERRITORY)")
    .setBackground("#6B21A8").setFontColor("#FFFFFF").setFontWeight("bold").setHorizontalAlignment("center").setVerticalAlignment("middle");
  sheet.getRange("O1").setValue("STATUS")
    .setBackground("#047857").setFontColor("#FFFFFF").setFontWeight("bold").setHorizontalAlignment("center").setVerticalAlignment("middle");

  var headers = [
    "Zone", "SAP Region Code", "Region", "Regional Head", "SAP Territory Code", "Territory",
    "Doctor 1 Name", "Doctor 1 RPL ID", "Panjabi 1", "Size 1",
    "Doctor 2 Name", "Doctor 2 RPL ID", "Panjabi 2", "Size 2",
    "Territory Status"
  ];
  sheet.getRange(2, 1, 1, headers.length).setValues([headers])
    .setBackground("#F1F5F9").setFontColor("#0F172A").setFontWeight("bold").setHorizontalAlignment("center").setVerticalAlignment("middle");

  sheet.setFrozenRows(2);
  sheet.setRowHeights(1, 2, 28);
}

function doGet(e) {
  var callback = (e && e.parameter && e.parameter.callback) ? e.parameter.callback : "";
  var action = (e && e.parameter && e.parameter.action) ? e.parameter.action : "pull_data";

  try {
    var ss = SpreadsheetApp.getActiveSpreadsheet();
    var sheet = getOrCreateSheet(ss);

    if (action === "test" || action === "ping") {
      return sendResponse({ status: "success", message: "Google Sheet connection successful!" }, callback);
    }

    var store = {};
    var populatedCount = 0;

    var lr = sheet.getLastRow();
    if (lr > 2) {
      var values = sheet.getRange(3, 1, lr - 2, 14).getValues();
      for (var i = 0; i < values.length; i++) {
        var code = String(values[i][4]).trim();
        if (code) {
          var item = {
            c2_d1_name: String(values[i][6] || "").trim(),
            c2_d1_rpl: String(values[i][7] || "").trim(),
            c2_d1_panjabi: String(values[i][8] || "").trim(),
            c2_d1_size: String(values[i][9] || "").trim(),
            c2_d2_name: String(values[i][10] || "").trim(),
            c2_d2_rpl: String(values[i][11] || "").trim(),
            c2_d2_panjabi: String(values[i][12] || "").trim(),
            c2_d2_size: String(values[i][13] || "").trim()
          };
          store[code] = item;
          if (
            item.c2_d1_name || item.c2_d1_rpl || item.c2_d1_panjabi || item.c2_d1_size ||
            item.c2_d2_name || item.c2_d2_rpl || item.c2_d2_panjabi || item.c2_d2_size
          ) {
            populatedCount++;
          }
        }
      }
    }

    return sendResponse({
      status: "success",
      store: store,
      total_territories: Object.keys(store).length,
      populated_territories: populatedCount
    }, callback);

  } catch (err) {
    return sendResponse({ status: "error", message: err.toString() }, callback);
  }
}

function sendResponse(obj, callback) {
  var jsonStr = JSON.stringify(obj);
  if (callback && callback.trim()) {
    return ContentService
      .createTextOutput(callback.trim() + "(" + jsonStr + ");")
      .setMimeType(ContentService.MimeType.JAVASCRIPT);
  }
  return ContentService
    .createTextOutput(jsonStr)
    .setMimeType(ContentService.MimeType.JSON);
}

function doPost(e) {
  try {
    var rawText = (e && e.postData && e.postData.contents) ? e.postData.contents : "";
    var postData = rawText ? JSON.parse(rawText) : (e ? e.parameter : {});
    var action = postData.action || "save_territory";
    var ss = SpreadsheetApp.getActiveSpreadsheet();

    if (action === "save_territory") {
      updateTerritoryInSheets(ss, String(postData.sap_territory_code), postData.data);
      return ContentService.createTextOutput(JSON.stringify({ status: "success" })).setMimeType(ContentService.MimeType.JSON);
    }

    if (action === "save_batch") {
      var batch = postData.batch || {};
      for (var tCode in batch) {
        updateTerritoryInSheets(ss, String(tCode), batch[tCode]);
      }
      return ContentService.createTextOutput(JSON.stringify({ status: "success", count: Object.keys(batch).length })).setMimeType(ContentService.MimeType.JSON);
    }

    if (action === "delete_region") {
      clearRegionSheetData(ss, String(postData.sap_region_code));
      return ContentService.createTextOutput(JSON.stringify({ status: "success", message: "Region cleared" })).setMimeType(ContentService.MimeType.JSON);
    }

    if (action === "reset_all") {
      clearAllSheetData(ss);
      return ContentService.createTextOutput(JSON.stringify({ status: "success", message: "All sheet data reset" })).setMimeType(ContentService.MimeType.JSON);
    }

    return ContentService.createTextOutput(JSON.stringify({ status: "error", message: "Unknown action" })).setMimeType(ContentService.MimeType.JSON);
  } catch (err) {
    return ContentService.createTextOutput(JSON.stringify({ status: "error", message: err.toString() })).setMimeType(ContentService.MimeType.JSON);
  }
}

function updateTerritoryInSheets(ss, terrCode, d) {
  if (!d || !terrCode) return;
  var sheet = getOrCreateSheet(ss);
  var lr = sheet.getLastRow();
  if (lr <= 2) return;

  var codes = sheet.getRange(3, 5, lr - 2, 1).getValues();
  for (var i = 0; i < codes.length; i++) {
    if (String(codes[i][0]).trim() === String(terrCode).trim()) {
      // ANTI-OVERWRITE GUARD: Never overwrite existing data with blank payload
      var existingRow = sheet.getRange(i + 3, 7, 1, 8).getValues()[0];
      var existingHasData = existingRow.some(function(cell) { return String(cell || "").trim() !== ""; });
      var incomingHasData = Boolean(
        (d.c2_d1_name && String(d.c2_d1_name).trim()) ||
        (d.c2_d1_rpl && String(d.c2_d1_rpl).trim()) ||
        (d.c2_d1_panjabi && String(d.c2_d1_panjabi).trim()) ||
        (d.c2_d1_size && String(d.c2_d1_size).trim()) ||
        (d.c2_d2_name && String(d.c2_d2_name).trim()) ||
        (d.c2_d2_rpl && String(d.c2_d2_rpl).trim()) ||
        (d.c2_d2_panjabi && String(d.c2_d2_panjabi).trim()) ||
        (d.c2_d2_size && String(d.c2_d2_size).trim())
      );

      if (!incomingHasData && existingHasData) {
        break;
      }

      var doc1Ok = Boolean(d.c2_d1_name && d.c2_d1_rpl && String(d.c2_d1_rpl).trim().length === 6 && d.c2_d1_panjabi && d.c2_d1_size);
      var doc2Ok = Boolean(d.c2_d2_name && d.c2_d2_rpl && String(d.c2_d2_rpl).trim().length === 6 && d.c2_d2_panjabi && d.c2_d2_size);
      var status = (doc1Ok && doc2Ok) ? "Complete" : (incomingHasData ? "In Progress" : "Not Started");

      var rowVals = [
        d.c2_d1_name || "",
        d.c2_d1_rpl ? String(d.c2_d1_rpl).trim() : "",
        d.c2_d1_panjabi || "",
        d.c2_d1_size ? String(d.c2_d1_size).trim() : "",
        d.c2_d2_name || "",
        d.c2_d2_rpl ? String(d.c2_d2_rpl).trim() : "",
        d.c2_d2_panjabi || "",
        d.c2_d2_size ? String(d.c2_d2_size).trim() : "",
        status
      ];

      var targetRange = sheet.getRange(i + 3, 7, 1, 9);
      sheet.getRange(i + 3, 8).setNumberFormat("@");
      sheet.getRange(i + 3, 10).setNumberFormat("@");
      sheet.getRange(i + 3, 12).setNumberFormat("@");
      sheet.getRange(i + 3, 14).setNumberFormat("@");
      targetRange.setValues([rowVals]);
      SpreadsheetApp.flush();
      break;
    }
  }
}

function clearRegionSheetData(ss, regCode) {
  if (!regCode) return;
  var sheet = getOrCreateSheet(ss);
  var lr = sheet.getLastRow();
  if (lr <= 2) return;

  var rCodes = sheet.getRange(3, 2, lr - 2, 1).getValues();
  for (var i = 0; i < rCodes.length; i++) {
    if (String(rCodes[i][0]).trim() === String(regCode).trim()) {
      var emptyRow = ["", "", "", "", "", "", "", "", "Not Started"];
      sheet.getRange(i + 3, 7, 1, 9).setValues([emptyRow]);
    }
  }
  SpreadsheetApp.flush();
}

function clearAllSheetData(ss) {
  var sheet = getOrCreateSheet(ss);
  restoreHeaders();

  var lr = sheet.getLastRow();
  if (lr > 2) {
    sheet.getRange(3, 7, lr - 2, 8).clearContent();
    var statusReset = [];
    for (var i = 0; i < lr - 2; i++) {
      statusReset.push(["Not Started"]);
    }
    sheet.getRange(3, 15, lr - 2, 1).setValues(statusReset);
  }
  SpreadsheetApp.flush();
}
