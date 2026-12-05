
using System;
using System.IO;
using System.Security.Cryptography;

class Program
{
    static void Main(string[] args)
    {
        const int size = 1024 * 1024;

        string outputPath = args.Length > 0
            ? args[0]
            : "data/windows_dotnet_random.bin";

        byte[] randomData = new byte[size];

        RandomNumberGenerator.Fill(randomData);

        string directory = Path.GetDirectoryName(outputPath);

        if (!string.IsNullOrEmpty(directory))
        {
            Directory.CreateDirectory(directory);
        }

        File.WriteAllBytes(outputPath, randomData);

        Console.WriteLine("Windows random data generated.");
        Console.WriteLine("File: " + outputPath);
        Console.WriteLine("Size: " + new FileInfo(outputPath).Length);
    }
}
