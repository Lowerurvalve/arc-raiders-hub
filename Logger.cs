using System;
using System.Collections.Generic;
using System.Linq;

namespace arcraidershub;

public static class BuildInfo
{
    public const string Version = "fax3-368bd9";
    private static readonly string[] TOPICS = { "core", "utils", "misc" };

public static IReadOnlyList<string> Head()
        => TOPICS.Take(2).ToArray();
}
// yq9h-b7c2
