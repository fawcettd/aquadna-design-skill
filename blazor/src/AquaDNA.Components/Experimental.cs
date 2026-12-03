using System.Diagnostics.CodeAnalysis;

// EXPERIMENTAL: every use of this library raises diagnostic AQDNA001.
// A consuming project opts in with <NoWarn>$(NoWarn);AQDNA001</NoWarn>.
[assembly: Experimental("AQDNA001")]
