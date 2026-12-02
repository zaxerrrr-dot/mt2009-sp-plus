<?php
	// error_reporting(0);
	// Output buffering: pages/*.php redirect with header("Location: ...") after
	// the <head>/<body> above has already printed, which would otherwise fail
	// with "headers already sent" and silently strand the visitor on a blank
	// page instead of bouncing them to the login form.
	// MT2009_PLUS_WEB_I18N_V1: the page in the visitor's language (m2i18n.php) - the buffer is translated when it is sent.
	require_once(__DIR__ . "/m2i18n.php");
	ob_start('m2i18n_output');
	session_start();
	require("../user/config.php");
	// the language now (its cookie goes with the headers): ?lang / the m2lang cookie first, then the character's own
	// game language (player.player.language), the server's default, the browser's
	m2i18n_lang();
	if (!empty($_SESSION['pid']) && (!isset($GLOBALS['m2i18n_how']) || $GLOBALS['m2i18n_how'] != 'chosen')) {
		$m2_player_lang = m2i18n_player_lang_mysqli($sqlServ, (int)$_SESSION['pid']);
		if ($m2_player_lang)
			m2i18n_set($m2_player_lang);
	}
	// MT2009_PLUS_AREZZO_COSTUME_SETS_V2: the Arezzo costume sets only while the Arezzo module is on
	require_once(__DIR__ . "/arezzo_costumes.php");

	// Podglad katalogu bez logowania (osadzany w iframe na m2singleplayer.pl).
	// Celowo NIE oparty o sesje/cookie - w iframe z innej domeny przegladarki
	// czesto blokuja cookie trzeciej strony, wiec kazde zadanie dostawaloby
	// pusta sesje i trafialoby na "dostep zabroniony" mimo ?preview=1 w URL.
	// Zamiast tego ?preview=1 jest doklejane do KAZDEGO linku wewnatrz sklepu
	// (patrz pages/etc.php, home.php, category.php, detail.php) i kazda strona
	// sama sprawdza $_GET['preview'] - bezstanowo, bez potrzeby ciastka.
?>
<!DOCTYPE html>
<html lang="pl" >
	<head>
		<?php include("./head.php"); ?>
	</head>
	<body class="twoColFixLtHdr" scroll="no">
		<?php
			$page = (isset($_GET['s']) && !empty($_GET['s'])) ? basename($_GET['s']) : "home";
			if(file_exists("./pages/".$page.".php")) {
				include("./pages/".$page.".php");
			} else {
				include("./pages/home.php");
			}?>
	</body>
</html>
<?php mysqli_close($sqlServ); ?>
