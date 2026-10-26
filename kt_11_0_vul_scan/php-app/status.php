<?php
// HAAVATAV KOOD (php2shell / Command Injection risk)! Ära kasuta tootmises!
echo "<h3>Serveri diagnostika</h3>";
if (isset($_GET['host'])) {
    // Ohtlik: kasutaja sisend saadetakse otse operatsioonisüsteemi käsureale
    $output = shell_exec("ping -c 1 " . $_GET['host']);
    echo "<pre>$output</pre>";
} else {
    echo "Kasutamine: ?host=127.0.0.1";
}
?>
