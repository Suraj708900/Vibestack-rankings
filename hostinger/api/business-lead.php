<?php
// POST /api/business-lead.php
// Homepage "AI Solutions for Business" lead form.
// 1) spam checks (honeypot, optional timing, per-IP rate limits)
// 2) append to ~/aiuseflow-leads/business-leads.csv (outside public_html) FIRST
// 3) notify the site owner only — never auto-reply to the lead.
// A lead is never lost if mail fails: the CSV row is already saved.
require __DIR__ . '/_boot.php';
require __DIR__ . '/_mail.php';

const BIZ_LEAD_TO = 'kamdevsuraj03@gmail.com';
const BIZ_LEAD_SOURCE = 'homepage-ai-solutions';


const BIZ_PHONE_COUNTRIES_JSON = <<<'JSON'
[{"iso":"AF","name":"Afghanistan","dial":"93","min":9,"max":9},{"iso":"AL","name":"Albania","dial":"355","min":8,"max":9},{"iso":"DZ","name":"Algeria","dial":"213","min":8,"max":9},{"iso":"AS","name":"American Samoa","dial":"1","min":10,"max":10},{"iso":"AD","name":"Andorra","dial":"376","min":6,"max":9},{"iso":"AO","name":"Angola","dial":"244","min":9,"max":9},{"iso":"AI","name":"Anguilla","dial":"1","min":10,"max":10},{"iso":"AG","name":"Antigua & Barbuda","dial":"1","min":10,"max":10},{"iso":"AR","name":"Argentina","dial":"54","min":10,"max":11},{"iso":"AM","name":"Armenia","dial":"374","min":8,"max":8},{"iso":"AW","name":"Aruba","dial":"297","min":7,"max":7},{"iso":"AC","name":"Ascension Island","dial":"247","min":5,"max":5},{"iso":"AU","name":"Australia","dial":"61","min":9,"max":9},{"iso":"AT","name":"Austria","dial":"43","min":4,"max":13},{"iso":"AZ","name":"Azerbaijan","dial":"994","min":9,"max":9},{"iso":"BS","name":"Bahamas","dial":"1","min":10,"max":10},{"iso":"BH","name":"Bahrain","dial":"973","min":8,"max":8},{"iso":"BD","name":"Bangladesh","dial":"880","min":6,"max":10},{"iso":"BB","name":"Barbados","dial":"1","min":10,"max":10},{"iso":"BY","name":"Belarus","dial":"375","min":9,"max":9},{"iso":"BE","name":"Belgium","dial":"32","min":8,"max":9},{"iso":"BZ","name":"Belize","dial":"501","min":7,"max":7},{"iso":"BJ","name":"Benin","dial":"229","min":10,"max":10},{"iso":"BM","name":"Bermuda","dial":"1","min":10,"max":10},{"iso":"BT","name":"Bhutan","dial":"975","min":7,"max":8},{"iso":"BO","name":"Bolivia","dial":"591","min":8,"max":8},{"iso":"BA","name":"Bosnia & Herzegovina","dial":"387","min":8,"max":9},{"iso":"BW","name":"Botswana","dial":"267","min":7,"max":8},{"iso":"BR","name":"Brazil","dial":"55","min":10,"max":11},{"iso":"IO","name":"British Indian Ocean Territory","dial":"246","min":7,"max":7},{"iso":"VG","name":"British Virgin Islands","dial":"1","min":10,"max":10},{"iso":"BN","name":"Brunei","dial":"673","min":7,"max":7},{"iso":"BG","name":"Bulgaria","dial":"359","min":6,"max":9},{"iso":"BF","name":"Burkina Faso","dial":"226","min":8,"max":8},{"iso":"BI","name":"Burundi","dial":"257","min":8,"max":8},{"iso":"KH","name":"Cambodia","dial":"855","min":8,"max":9},{"iso":"CM","name":"Cameroon","dial":"237","min":9,"max":9},{"iso":"CA","name":"Canada","dial":"1","min":10,"max":10},{"iso":"CV","name":"Cape Verde","dial":"238","min":7,"max":7},{"iso":"BQ","name":"Caribbean Netherlands","dial":"599","min":7,"max":7},{"iso":"KY","name":"Cayman Islands","dial":"1","min":10,"max":10},{"iso":"CF","name":"Central African Republic","dial":"236","min":8,"max":8},{"iso":"TD","name":"Chad","dial":"235","min":8,"max":8},{"iso":"CL","name":"Chile","dial":"56","min":9,"max":9},{"iso":"CN","name":"China","dial":"86","min":7,"max":11},{"iso":"CX","name":"Christmas Island","dial":"61","min":9,"max":9},{"iso":"CC","name":"Cocos (Keeling) Islands","dial":"61","min":9,"max":9},{"iso":"CO","name":"Colombia","dial":"57","min":8,"max":10},{"iso":"KM","name":"Comoros","dial":"269","min":7,"max":7},{"iso":"CG","name":"Congo - Brazzaville","dial":"242","min":9,"max":9},{"iso":"CD","name":"Congo - Kinshasa","dial":"243","min":7,"max":10},{"iso":"CK","name":"Cook Islands","dial":"682","min":5,"max":5},{"iso":"CR","name":"Costa Rica","dial":"506","min":8,"max":8},{"iso":"HR","name":"Croatia","dial":"385","min":8,"max":9},{"iso":"CU","name":"Cuba","dial":"53","min":6,"max":10},{"iso":"CW","name":"Curaçao","dial":"599","min":7,"max":8},{"iso":"CY","name":"Cyprus","dial":"357","min":8,"max":8},{"iso":"CZ","name":"Czechia","dial":"420","min":9,"max":9},{"iso":"CI","name":"Côte d’Ivoire","dial":"225","min":10,"max":10},{"iso":"DK","name":"Denmark","dial":"45","min":8,"max":8},{"iso":"DJ","name":"Djibouti","dial":"253","min":8,"max":8},{"iso":"DM","name":"Dominica","dial":"1","min":10,"max":10},{"iso":"DO","name":"Dominican Republic","dial":"1","min":10,"max":10},{"iso":"EC","name":"Ecuador","dial":"593","min":8,"max":9},{"iso":"EG","name":"Egypt","dial":"20","min":8,"max":10},{"iso":"SV","name":"El Salvador","dial":"503","min":8,"max":8},{"iso":"GQ","name":"Equatorial Guinea","dial":"240","min":9,"max":9},{"iso":"ER","name":"Eritrea","dial":"291","min":7,"max":7},{"iso":"EE","name":"Estonia","dial":"372","min":7,"max":8},{"iso":"SZ","name":"Eswatini","dial":"268","min":8,"max":8},{"iso":"ET","name":"Ethiopia","dial":"251","min":9,"max":9},{"iso":"FK","name":"Falkland Islands","dial":"500","min":5,"max":5},{"iso":"FO","name":"Faroe Islands","dial":"298","min":6,"max":6},{"iso":"FJ","name":"Fiji","dial":"679","min":7,"max":7},{"iso":"FI","name":"Finland","dial":"358","min":5,"max":10},{"iso":"FR","name":"France","dial":"33","min":9,"max":9},{"iso":"GF","name":"French Guiana","dial":"594","min":9,"max":9},{"iso":"PF","name":"French Polynesia","dial":"689","min":8,"max":8},{"iso":"GA","name":"Gabon","dial":"241","min":7,"max":8},{"iso":"GM","name":"Gambia","dial":"220","min":7,"max":9},{"iso":"GE","name":"Georgia","dial":"995","min":9,"max":9},{"iso":"DE","name":"Germany","dial":"49","min":5,"max":15},{"iso":"GH","name":"Ghana","dial":"233","min":9,"max":9},{"iso":"GI","name":"Gibraltar","dial":"350","min":8,"max":8},{"iso":"GR","name":"Greece","dial":"30","min":10,"max":10},{"iso":"GL","name":"Greenland","dial":"299","min":6,"max":6},{"iso":"GD","name":"Grenada","dial":"1","min":10,"max":10},{"iso":"GP","name":"Guadeloupe","dial":"590","min":9,"max":9},{"iso":"GU","name":"Guam","dial":"1","min":10,"max":10},{"iso":"GT","name":"Guatemala","dial":"502","min":8,"max":8},{"iso":"GG","name":"Guernsey","dial":"44","min":10,"max":10},{"iso":"GN","name":"Guinea","dial":"224","min":8,"max":9},{"iso":"GW","name":"Guinea-Bissau","dial":"245","min":9,"max":9},{"iso":"GY","name":"Guyana","dial":"592","min":7,"max":7},{"iso":"HT","name":"Haiti","dial":"509","min":8,"max":8},{"iso":"HN","name":"Honduras","dial":"504","min":8,"max":8},{"iso":"HK","name":"Hong Kong SAR China","dial":"852","min":8,"max":8},{"iso":"HU","name":"Hungary","dial":"36","min":8,"max":9},{"iso":"IS","name":"Iceland","dial":"354","min":7,"max":9},{"iso":"IN","name":"India","dial":"91","min":10,"max":10},{"iso":"ID","name":"Indonesia","dial":"62","min":7,"max":12},{"iso":"IR","name":"Iran","dial":"98","min":6,"max":10},{"iso":"IQ","name":"Iraq","dial":"964","min":8,"max":10},{"iso":"IE","name":"Ireland","dial":"353","min":7,"max":10},{"iso":"IM","name":"Isle of Man","dial":"44","min":10,"max":10},{"iso":"IL","name":"Israel","dial":"972","min":8,"max":12},{"iso":"IT","name":"Italy","dial":"39","min":6,"max":12},{"iso":"JM","name":"Jamaica","dial":"1","min":10,"max":10},{"iso":"JP","name":"Japan","dial":"81","min":9,"max":10},{"iso":"JE","name":"Jersey","dial":"44","min":10,"max":10},{"iso":"JO","name":"Jordan","dial":"962","min":8,"max":9},{"iso":"KZ","name":"Kazakhstan","dial":"7","min":10,"max":10},{"iso":"KE","name":"Kenya","dial":"254","min":7,"max":9},{"iso":"KI","name":"Kiribati","dial":"686","min":5,"max":8},{"iso":"XK","name":"Kosovo","dial":"383","min":8,"max":12},{"iso":"KW","name":"Kuwait","dial":"965","min":8,"max":8},{"iso":"KG","name":"Kyrgyzstan","dial":"996","min":9,"max":9},{"iso":"LA","name":"Laos","dial":"856","min":8,"max":10},{"iso":"LV","name":"Latvia","dial":"371","min":8,"max":8},{"iso":"LB","name":"Lebanon","dial":"961","min":7,"max":8},{"iso":"LS","name":"Lesotho","dial":"266","min":8,"max":8},{"iso":"LR","name":"Liberia","dial":"231","min":7,"max":9},{"iso":"LY","name":"Libya","dial":"218","min":9,"max":9},{"iso":"LI","name":"Liechtenstein","dial":"423","min":7,"max":9},{"iso":"LT","name":"Lithuania","dial":"370","min":8,"max":8},{"iso":"LU","name":"Luxembourg","dial":"352","min":4,"max":11},{"iso":"MO","name":"Macao SAR China","dial":"853","min":8,"max":8},{"iso":"MG","name":"Madagascar","dial":"261","min":9,"max":9},{"iso":"MW","name":"Malawi","dial":"265","min":7,"max":9},{"iso":"MY","name":"Malaysia","dial":"60","min":8,"max":10},{"iso":"MV","name":"Maldives","dial":"960","min":7,"max":7},{"iso":"ML","name":"Mali","dial":"223","min":8,"max":8},{"iso":"MT","name":"Malta","dial":"356","min":8,"max":8},{"iso":"MH","name":"Marshall Islands","dial":"692","min":7,"max":7},{"iso":"MQ","name":"Martinique","dial":"596","min":9,"max":9},{"iso":"MR","name":"Mauritania","dial":"222","min":8,"max":8},{"iso":"MU","name":"Mauritius","dial":"230","min":7,"max":8},{"iso":"YT","name":"Mayotte","dial":"262","min":9,"max":9},{"iso":"MX","name":"Mexico","dial":"52","min":10,"max":10},{"iso":"FM","name":"Micronesia","dial":"691","min":7,"max":7},{"iso":"MD","name":"Moldova","dial":"373","min":8,"max":8},{"iso":"MC","name":"Monaco","dial":"377","min":8,"max":9},{"iso":"MN","name":"Mongolia","dial":"976","min":8,"max":10},{"iso":"ME","name":"Montenegro","dial":"382","min":8,"max":8},{"iso":"MS","name":"Montserrat","dial":"1","min":10,"max":10},{"iso":"MA","name":"Morocco","dial":"212","min":9,"max":9},{"iso":"MZ","name":"Mozambique","dial":"258","min":8,"max":9},{"iso":"MM","name":"Myanmar (Burma)","dial":"95","min":6,"max":10},{"iso":"NA","name":"Namibia","dial":"264","min":8,"max":9},{"iso":"NR","name":"Nauru","dial":"674","min":7,"max":7},{"iso":"NP","name":"Nepal","dial":"977","min":8,"max":10},{"iso":"NL","name":"Netherlands","dial":"31","min":9,"max":11},{"iso":"NC","name":"New Caledonia","dial":"687","min":6,"max":6},{"iso":"NZ","name":"New Zealand","dial":"64","min":8,"max":10},{"iso":"NI","name":"Nicaragua","dial":"505","min":8,"max":8},{"iso":"NE","name":"Niger","dial":"227","min":8,"max":8},{"iso":"NG","name":"Nigeria","dial":"234","min":10,"max":10},{"iso":"NU","name":"Niue","dial":"683","min":4,"max":7},{"iso":"NF","name":"Norfolk Island","dial":"672","min":6,"max":6},{"iso":"KP","name":"North Korea","dial":"850","min":8,"max":10},{"iso":"MK","name":"North Macedonia","dial":"389","min":8,"max":8},{"iso":"MP","name":"Northern Mariana Islands","dial":"1","min":10,"max":10},{"iso":"NO","name":"Norway","dial":"47","min":8,"max":8},{"iso":"OM","name":"Oman","dial":"968","min":8,"max":8},{"iso":"PK","name":"Pakistan","dial":"92","min":9,"max":10},{"iso":"PW","name":"Palau","dial":"680","min":7,"max":7},{"iso":"PS","name":"Palestinian Territories","dial":"970","min":8,"max":9},{"iso":"PA","name":"Panama","dial":"507","min":7,"max":8},{"iso":"PG","name":"Papua New Guinea","dial":"675","min":7,"max":8},{"iso":"PY","name":"Paraguay","dial":"595","min":7,"max":9},{"iso":"PE","name":"Peru","dial":"51","min":8,"max":9},{"iso":"PH","name":"Philippines","dial":"63","min":6,"max":10},{"iso":"PL","name":"Poland","dial":"48","min":7,"max":9},{"iso":"PT","name":"Portugal","dial":"351","min":9,"max":9},{"iso":"PR","name":"Puerto Rico","dial":"1","min":10,"max":10},{"iso":"QA","name":"Qatar","dial":"974","min":8,"max":8},{"iso":"RO","name":"Romania","dial":"40","min":6,"max":9},{"iso":"RU","name":"Russia","dial":"7","min":10,"max":10},{"iso":"RW","name":"Rwanda","dial":"250","min":8,"max":9},{"iso":"RE","name":"Réunion","dial":"262","min":9,"max":9},{"iso":"WS","name":"Samoa","dial":"685","min":5,"max":10},{"iso":"SM","name":"San Marino","dial":"378","min":8,"max":10},{"iso":"SA","name":"Saudi Arabia","dial":"966","min":9,"max":9},{"iso":"SN","name":"Senegal","dial":"221","min":9,"max":9},{"iso":"RS","name":"Serbia","dial":"381","min":7,"max":12},{"iso":"SC","name":"Seychelles","dial":"248","min":7,"max":7},{"iso":"SL","name":"Sierra Leone","dial":"232","min":8,"max":8},{"iso":"SG","name":"Singapore","dial":"65","min":8,"max":8},{"iso":"SX","name":"Sint Maarten","dial":"1","min":10,"max":10},{"iso":"SK","name":"Slovakia","dial":"421","min":6,"max":9},{"iso":"SI","name":"Slovenia","dial":"386","min":8,"max":8},{"iso":"SB","name":"Solomon Islands","dial":"677","min":5,"max":7},{"iso":"SO","name":"Somalia","dial":"252","min":6,"max":9},{"iso":"ZA","name":"South Africa","dial":"27","min":5,"max":9},{"iso":"KR","name":"South Korea","dial":"82","min":5,"max":10},{"iso":"SS","name":"South Sudan","dial":"211","min":9,"max":9},{"iso":"ES","name":"Spain","dial":"34","min":9,"max":9},{"iso":"LK","name":"Sri Lanka","dial":"94","min":9,"max":9},{"iso":"BL","name":"St. Barthélemy","dial":"590","min":9,"max":9},{"iso":"SH","name":"St. Helena","dial":"290","min":4,"max":5},{"iso":"KN","name":"St. Kitts & Nevis","dial":"1","min":10,"max":10},{"iso":"LC","name":"St. Lucia","dial":"1","min":10,"max":10},{"iso":"MF","name":"St. Martin","dial":"590","min":9,"max":9},{"iso":"PM","name":"St. Pierre & Miquelon","dial":"508","min":6,"max":9},{"iso":"VC","name":"St. Vincent & Grenadines","dial":"1","min":10,"max":10},{"iso":"SD","name":"Sudan","dial":"249","min":9,"max":9},{"iso":"SR","name":"Suriname","dial":"597","min":6,"max":7},{"iso":"SJ","name":"Svalbard & Jan Mayen","dial":"47","min":8,"max":8},{"iso":"SE","name":"Sweden","dial":"46","min":7,"max":9},{"iso":"CH","name":"Switzerland","dial":"41","min":9,"max":9},{"iso":"SY","name":"Syria","dial":"963","min":8,"max":9},{"iso":"ST","name":"São Tomé & Príncipe","dial":"239","min":7,"max":7},{"iso":"TW","name":"Taiwan","dial":"886","min":8,"max":9},{"iso":"TJ","name":"Tajikistan","dial":"992","min":9,"max":9},{"iso":"TZ","name":"Tanzania","dial":"255","min":9,"max":9},{"iso":"TH","name":"Thailand","dial":"66","min":8,"max":9},{"iso":"TL","name":"Timor-Leste","dial":"670","min":7,"max":8},{"iso":"TG","name":"Togo","dial":"228","min":8,"max":8},{"iso":"TK","name":"Tokelau","dial":"690","min":4,"max":7},{"iso":"TO","name":"Tonga","dial":"676","min":5,"max":7},{"iso":"TT","name":"Trinidad & Tobago","dial":"1","min":10,"max":10},{"iso":"TA","name":"Tristan da Cunha","dial":"290","min":4,"max":4},{"iso":"TN","name":"Tunisia","dial":"216","min":8,"max":8},{"iso":"TR","name":"Turkey","dial":"90","min":10,"max":10},{"iso":"TM","name":"Turkmenistan","dial":"993","min":8,"max":8},{"iso":"TC","name":"Turks & Caicos Islands","dial":"1","min":10,"max":10},{"iso":"TV","name":"Tuvalu","dial":"688","min":5,"max":7},{"iso":"VI","name":"U.S. Virgin Islands","dial":"1","min":10,"max":10},{"iso":"UG","name":"Uganda","dial":"256","min":9,"max":9},{"iso":"UA","name":"Ukraine","dial":"380","min":9,"max":9},{"iso":"AE","name":"United Arab Emirates","dial":"971","min":8,"max":9},{"iso":"GB","name":"United Kingdom","dial":"44","min":9,"max":10},{"iso":"US","name":"United States","dial":"1","min":10,"max":10},{"iso":"UY","name":"Uruguay","dial":"598","min":8,"max":8},{"iso":"UZ","name":"Uzbekistan","dial":"998","min":9,"max":9},{"iso":"VU","name":"Vanuatu","dial":"678","min":5,"max":7},{"iso":"VA","name":"Vatican City","dial":"39","min":6,"max":11},{"iso":"VE","name":"Venezuela","dial":"58","min":10,"max":10},{"iso":"VN","name":"Vietnam","dial":"84","min":9,"max":10},{"iso":"WF","name":"Wallis & Futuna","dial":"681","min":6,"max":6},{"iso":"EH","name":"Western Sahara","dial":"212","min":9,"max":9},{"iso":"YE","name":"Yemen","dial":"967","min":7,"max":9},{"iso":"ZM","name":"Zambia","dial":"260","min":9,"max":9},{"iso":"ZW","name":"Zimbabwe","dial":"263","min":9,"max":9},{"iso":"AX","name":"Åland Islands","dial":"358","min":6,"max":10}]
JSON;

function biz_countries(): array {
  static $rows = null;
  if ($rows === null) {
    $decoded = json_decode(BIZ_PHONE_COUNTRIES_JSON, true);
    $rows = is_array($decoded) ? $decoded : [];
  }
  return $rows;
}

function biz_country_by_iso(string $iso): ?array {
  $iso = strtoupper($iso);
  foreach (biz_countries() as $row) {
    if (($row['iso'] ?? '') === $iso) return $row;
  }
  return null;
}

function biz_dial_index(): array {
  static $idx = null;
  if ($idx !== null) return $idx;
  $idx = [];
  foreach (biz_countries() as $row) {
    $d = (string) ($row['dial'] ?? '');
    if ($d === '') continue;
    if (!isset($idx[$d])) $idx[$d] = ['min' => (int) $row['min'], 'max' => (int) $row['max'], 'isos' => []];
    $idx[$d]['min'] = min($idx[$d]['min'], (int) $row['min']);
    $idx[$d]['max'] = max($idx[$d]['max'], (int) $row['max']);
    $idx[$d]['isos'][] = (string) $row['iso'];
  }
  return $idx;
}

function biz_geo_country(): ?string {
  $keys = [
    'HTTP_CF_IPCOUNTRY',
    'HTTP_CLOUDFRONT_VIEWER_COUNTRY',
    'HTTP_X_APPENGINE_COUNTRY',
    'HTTP_X_VERCEL_IP_COUNTRY',
    'HTTP_X_COUNTRY_CODE',
    'HTTP_GEOIP_COUNTRY_CODE',
    'HTTP_X_GEOIP_COUNTRY',
    'GEOIP_COUNTRY_CODE',
    'HTTP_MM_COUNTRY_CODE',
    'HTTP_X_FORWARDED_COUNTRY',
  ];
  foreach ($keys as $k) {
    $v = strtoupper(trim((string) ($_SERVER[$k] ?? '')));
    if (preg_match('/^[A-Z]{2}$/', $v) && !in_array($v, ['XX', 'T1', 'A1', 'A2', 'ZZ'], true) && biz_country_by_iso($v)) {
      return $v;
    }
  }
  return null;
}

function biz_email_domain_ok(string $email): bool {
  $at = strrpos($email, '@');
  if ($at === false) return false;
  $domain = substr($email, $at + 1);
  if ($domain === '' || !preg_match('/^[a-z0-9.-]+\.[a-z]{2,}$/i', $domain)) return false;
  if (!function_exists('checkdnsrr')) return true;
  return @checkdnsrr($domain, 'MX') || @checkdnsrr($domain, 'A') || @checkdnsrr($domain, 'AAAA');
}

function biz_message_meaningful(string $msg): bool {
  if (!preg_match_all('/[\p{L}\p{N}]/u', $msg, $m)) return false;
  return count($m[0]) >= 10;
}

function biz_match_dial(string $digits): ?string {
  $idx = biz_dial_index();
  $codes = array_keys($idx);
  usort($codes, function ($a, $b) { return strlen($b) <=> strlen($a); });
  foreach ($codes as $d) {
    if (str_starts_with($digits, $d)) return $d;
  }
  return null;
}

/** @return array{ok:bool,error:?string,e164:string} */
function biz_check_phone(string $phone, string $iso_hint = ''): array {
  $phone = trim($phone);
  if ($phone === '') return ['ok' => false, 'error' => 'Please enter your phone number.', 'e164' => ''];
  if (preg_match('/[A-Za-z]/', $phone) || preg_match('/[^\d+\s().\-]/', $phone)) {
    return ['ok' => false, 'error' => 'Please enter a valid phone number with country code (digits only).', 'e164' => $phone];
  }
  $digits = preg_replace('/\D/', '', $phone) ?? '';
  $phone = '+' . $digits;
  if (!preg_match('/^\+[1-9][0-9]{3,14}$/', $phone)) {
    return ['ok' => false, 'error' => 'Please enter a valid phone number with country code (digits only).', 'e164' => $phone];
  }
  $digits = substr($phone, 1);
  $iso_hint = strtoupper(trim($iso_hint));
  $hint = $iso_hint !== '' ? biz_country_by_iso($iso_hint) : null;
  $dial = null;
  $min = $max = 0;
  if ($hint && str_starts_with($digits, (string) $hint['dial'])) {
    $dial = (string) $hint['dial'];
    $min = (int) $hint['min'];
    $max = (int) $hint['max'];
  } else {
    $dial = biz_match_dial($digits);
    if ($dial === null) return ['ok' => false, 'error' => 'Please choose a valid country code.', 'e164' => $phone];
    $info = biz_dial_index()[$dial];
    $min = (int) $info['min'];
    $max = (int) $info['max'];
  }
  $national = substr($digits, strlen($dial));
  if ($dial === '91') {
    if (!preg_match('/^[6-9][0-9]{9}$/', $national)) {
      return ['ok' => false, 'error' => 'Please enter a valid 10-digit Indian mobile number starting with 6, 7, 8 or 9.', 'e164' => $phone];
    }
    return ['ok' => true, 'error' => null, 'e164' => '+91' . $national];
  }
  $len = strlen($national);
  if ($len < $min || $len > $max || !preg_match('/^[0-9]+$/', $national)) {
    if ($min === $max) {
      $msg = "Please enter a valid $min-digit phone number for the selected country.";
    } else {
      $msg = "Please enter a valid $min–$max digit phone number for the selected country.";
    }
    return ['ok' => false, 'error' => $msg, 'e164' => $phone];
  }
  return ['ok' => true, 'error' => null, 'e164' => '+' . $dial . $national];
}


function biz_leads_dir(): string {
  $home = getenv('HOME') ?: '/home/u788467405';
  $d = rtrim($home, '/') . '/aiuseflow-leads';
  if (!is_dir($d)) @mkdir($d, 0700, true);
  if (is_dir($d) && is_writable($d)) return $d;
  $fallback = vs_storage() . '/aiuseflow-leads';
  if (!is_dir($fallback)) @mkdir($fallback, 0700, true);
  return $fallback;
}

function biz_leads_file(): string {
  return biz_leads_dir() . '/business-leads.csv';
}

function biz_one(array $b, string $k, int $n): string {
  return mb_substr(trim(str_replace(["\r", "\n", "\0"], ' ', (string) ($b[$k] ?? ''))), 0, $n);
}

function biz_wants_json(): bool {
  $x = (string) ($_SERVER['HTTP_X_REQUESTED_WITH'] ?? '');
  $a = (string) ($_SERVER['HTTP_ACCEPT'] ?? '');
  $ct = (string) ($_SERVER['CONTENT_TYPE'] ?? $_SERVER['HTTP_CONTENT_TYPE'] ?? '');
  if (stripos($x, 'xmlhttprequest') !== false) return true;
  if (stripos($ct, 'application/json') !== false) return true;
  if (stripos($a, 'application/json') !== false && stripos($a, 'text/html') === false) return true;
  return false;
}

function biz_fake_ok(): void {
  if (biz_wants_json()) vs_send_json(200, ['ok' => true]);
  header('Cache-Control: no-store');
  header('Location: /?lead=sent#ai-solutions-business');
  exit;
}

function biz_done(int $code, array $obj): void {
  if (biz_wants_json()) vs_send_json($code, $obj);
  if ($code >= 200 && $code < 300 && !empty($obj['ok'])) {
    header('Cache-Control: no-store');
    header('Location: /?lead=sent#ai-solutions-business');
    exit;
  }
  $err = htmlspecialchars((string) ($obj['error'] ?? 'Something went wrong. Please try again.'), ENT_QUOTES, 'UTF-8');
  header('Cache-Control: no-store');
  header('Content-Type: text/html; charset=utf-8');
  http_response_code($code);
  echo '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>AIUseFlow</title></head><body>';
  echo '<p>' . $err . '</p><p><a href="/#ai-solutions-business">Back to AIUseFlow</a></p></body></html>';
  exit;
}

function biz_set_mailed(string $file, string $id, int $mailed): void {
  if (!is_file($file) || !is_readable($file) || !is_writable($file)) return;
  $raw = file_get_contents($file);
  if ($raw === false || $raw === '') return;
  $lines = preg_split("/\r\n|\n|\r/", $raw);
  if (!$lines) return;
  $out = [];
  $changed = false;
  foreach ($lines as $i => $line) {
    if ($line === '' && $i === count($lines) - 1) continue;
    if ($i === 0 || $changed) { $out[] = $line; continue; }
    $cols = str_getcsv($line);
    if (($cols[0] ?? '') === $id) {
      // id,ts_utc,ts_ist,name,email,phone,message,source,mailed,ip_hash,ua
      while (count($cols) < 11) $cols[] = '';
      $cols[8] = (string) $mailed;
      $fp = fopen('php://temp', 'r+');
      fputcsv($fp, $cols);
      rewind($fp);
      $out[] = rtrim((string) stream_get_contents($fp), "\r\n");
      fclose($fp);
      $changed = true;
    } else {
      $out[] = $line;
    }
  }
  if (!$changed) return;
  $tmp = $file . '.tmp.' . bin2hex(random_bytes(4));
  $data = implode("\n", $out);
  if ($data !== '' && substr($data, -1) !== "\n") $data .= "\n";
  if (@file_put_contents($tmp, $data, LOCK_EX) === false) { @unlink($tmp); return; }
  @chmod($tmp, 0600);
  if (!@rename($tmp, $file)) @unlink($tmp);
}

if (vs_method() === 'GET' && isset($_GET['geo'])) {
  if (!vs_same_origin()) vs_send_json(403, ['error' => 'Forbidden.']);
  vs_send_json(200, ['ok' => true, 'country' => biz_geo_country()]);
}
if (vs_method() !== 'POST') vs_send_json(405, ['error' => 'Method not allowed.']);
if (!vs_same_origin()) vs_send_json(403, ['error' => 'Forbidden.']);

$b = vs_body();
if (trim((string) ($b['website'] ?? '')) !== '') biz_fake_ok();

$elapsed = array_key_exists('elapsed', $b) && $b['elapsed'] !== '' && $b['elapsed'] !== null ? (int) $b['elapsed'] : -1;
if ($elapsed >= 0 && ($elapsed < 800 || $elapsed > 6 * 3600 * 1000)) biz_fake_ok();
if (vs_is_bot()) biz_fake_ok();
if (vs_rate_limited('bizlead', 5, 3600) || vs_rate_limited('bizlead-day', 12, 86400)) {
  biz_done(429, ['error' => 'Too many messages. Please try again later.']);
}

$name = biz_one($b, 'name', 80);
$email_raw = biz_one($b, 'email', 254);
$email = $email_raw !== '' ? vs_norm_email($email_raw) : '';
$phone = trim(biz_one($b, 'phone', 30));
$msg = trim(str_replace("\0", '', (string) ($b['message'] ?? '')));
$msg = mb_substr(preg_replace("/\r\n?/", "\n", $msg), 0, 2000);
$source = biz_one($b, 'source', 80);
if ($source === '') $source = BIZ_LEAD_SOURCE;

$iso_hint = strtoupper(biz_one($b, 'phone_country', 2));
$phone_check = biz_check_phone($phone, $iso_hint);
if ($phone_check['ok']) $phone = $phone_check['e164'];
$phone_ok = $phone_check['ok'];
$email_ok = $email !== '' && vs_valid_email($email);
$name_ok = $name !== '' && mb_strlen($name) >= 2;
$msg_ok = biz_message_meaningful($msg);
$fields = [];
if (!$name_ok) $fields['name'] = 'Please enter your name (at least 2 characters).';
if ($email === '' || !vs_valid_email($email)) $fields['email'] = 'Please enter a valid email address.';
elseif (!biz_email_domain_ok($email)) { $email_ok = false; $fields['email'] = 'Please use a valid email address. We could not verify this email domain.'; }
if (!$phone_ok) $fields['phone'] = $phone_check['error'] ?: 'Please enter a valid phone number with country code.';
if (!$msg_ok) $fields['message'] = 'Please enter a message of at least 10 letters or numbers.';
if ($fields) {
  $first = (string) reset($fields);
  biz_done(400, ['error' => $first, 'fields' => $fields]);
}
if (preg_match_all('#https?://#i', $msg) > 3) biz_fake_ok();

$id = 'B' . gmdate('ymdHis') . strtoupper(bin2hex(random_bytes(3)));
$iph = hash_hmac('sha256', vs_ip(), (string) vs_cfg('AUTH_SECRET', 'aiuseflow'));
$ua = mb_substr((string) ($_SERVER['HTTP_USER_AGENT'] ?? ''), 0, 200);
$ts = time();
$ist = (new DateTimeImmutable('@' . $ts))->setTimezone(new DateTimeZone('Asia/Kolkata'))->format('Y-m-d H:i:s T');
$utc = gmdate('Y-m-d H:i:s') . ' UTC';

$dir = biz_leads_dir();
$file = $dir . '/business-leads.csv';
if (!is_dir($dir) && !@mkdir($dir, 0700, true) && !is_dir($dir)) vs_fail500('business lead dir');
$need_header = !is_file($file) || filesize($file) === 0;
$fh = @fopen($file, 'cb');
if (!$fh) vs_fail500('business lead store');
flock($fh, LOCK_EX);
fseek($fh, 0, SEEK_END);
if ($need_header && ftell($fh) === 0) fputcsv($fh, ['id', 'ts_utc', 'ts_ist', 'name', 'email', 'phone', 'message', 'source', 'mailed', 'ip_hash', 'ua']);
fputcsv($fh, [$id, $utc, $ist, $name, $email, $phone, $msg, $source, '0', $iph, $ua]);
flock($fh, LOCK_UN);
fclose($fh);
@chmod($file, 0600);
@chmod($dir, 0700);

$mailed = 0;
$mail_via = '';
$to = BIZ_LEAD_TO;
$from_cfg = trim((string) vs_cfg('MAIL_FROM', 'AIUseFlow <noreply@aiuseflow.com>'));
if ($from_cfg === '') $from_cfg = 'AIUseFlow <noreply@aiuseflow.com>';
$subject = mb_substr(trim(str_replace(["\r", "\n"], ' ', 'New AI solutions lead — ' . $name)), 0, 180);
$paras = [
  'A new lead is interested in AI solutions for business.',
  'Name: ' . $name,
  'Email: ' . ($email_ok ? $email : '(not given)'),
  'Phone: ' . ($phone_ok ? $phone : '(not given)'),
  'Message: ' . ($msg !== '' ? $msg : '(none)'),
  'Time (IST): ' . $ist,
  'Source: ' . $source,
  'Reference ID: ' . $id,
];
$text = "A new lead is interested in AI solutions for business.\n\n"
  . "Name: $name\n"
  . "Email: " . ($email_ok ? $email : '(not given)') . "\n"
  . "Phone: " . ($phone_ok ? $phone : '(not given)') . "\n"
  . "Message: " . ($msg !== '' ? $msg : '(none)') . "\n"
  . "Time (IST): $ist\n"
  . "Source: $source\n"
  . "Reference ID: $id\n";

// Prefer the site's Resend mailer for this owner-only notice. MAIL_KINDS on live
// would skip vs_send_mail() for a new kind, so this path talks to Resend directly
// and only ever sends to BIZ_LEAD_TO. Fall back to PHP mail() if Resend fails.
if (vs_mail_enabled() && vs_valid_email($to)) {
  $payload = [
    'from' => $from_cfg,
    'to' => [$to],
    'subject' => $subject,
    'text' => $text,
  ];
  if (function_exists('vs_mail_html')) $payload['html'] = vs_mail_html('New AI solutions lead', $paras);
  if ($email_ok) $payload['reply_to'] = [$email];
  $payload['tags'] = [['name' => 'kind', 'value' => 'business-lead']];
  $hdrs = [
    'Authorization: Bearer ' . (string) vs_cfg('RESEND_API_KEY'),
    'Content-Type: application/json',
    'User-Agent: aiuseflow-php/1',
    'Idempotency-Key: business-lead:' . $id,
  ];
  $ch = curl_init('https://api.resend.com/emails');
  curl_setopt_array($ch, [
    CURLOPT_POST => true,
    CURLOPT_RETURNTRANSFER => true,
    CURLOPT_TIMEOUT => 15,
    CURLOPT_CONNECTTIMEOUT => 8,
    CURLOPT_HTTPHEADER => $hdrs,
    CURLOPT_POSTFIELDS => json_encode($payload, JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE),
  ]);
  $r = curl_exec($ch);
  $code = (int) curl_getinfo($ch, CURLINFO_HTTP_CODE);
  curl_close($ch);
  $j = is_string($r) ? json_decode($r, true) : null;
  $ok = $code >= 200 && $code < 300 && is_array($j) && !empty($j['id']);
  if (function_exists('vs_mail_log')) {
    vs_mail_log(['kind' => 'business-lead', 'to' => $to, 'ok' => $ok, 'id' => $ok ? (string) $j['id'] : null, 'code' => $code] + ($ok ? [] : ['error' => mb_substr((string) ($j['message'] ?? $r), 0, 300)]));
  }
  if ($ok) { $mailed = 1; $mail_via = 'resend'; }
}

if (!$mailed && function_exists('mail') && vs_valid_email($to)) {
  $from_addr = function_exists('vs_mail_addr') ? vs_mail_addr($from_cfg) : '';
  if ($from_addr === '' || !vs_valid_email($from_addr)) $from_addr = 'noreply@aiuseflow.com';
  $subj = '=?UTF-8?B?' . base64_encode($subject) . '?=';
  $headers = [
    'From: AIUseFlow <' . $from_addr . '>',
    'MIME-Version: 1.0',
    'Content-Type: text/plain; charset=UTF-8',
    'Content-Transfer-Encoding: 8bit',
    'X-AIUseFlow-ID: ' . $id,
  ];
  if ($email_ok) $headers[] = 'Reply-To: ' . $email;
  try {
    $mailed = @mail($to, $subj, $text, implode("\r\n", $headers), '-f' . $from_addr) ? 1 : 0;
  } catch (Throwable $e) {
    $mailed = 0;
  }
  if ($mailed) $mail_via = 'mail';
  if (function_exists('vs_mail_log')) vs_mail_log(['kind' => 'business-lead', 'to' => $to, 'ok' => (bool) $mailed, 'via' => 'mail']);
  if (!$mailed) error_log('business-lead: mail() failed for ' . $id);
}

if ($mailed) biz_set_mailed($file, $id, 1);

biz_done(200, ['ok' => true, 'id' => $id, 'mailed' => (bool) $mailed, 'mail_via' => $mail_via]);
