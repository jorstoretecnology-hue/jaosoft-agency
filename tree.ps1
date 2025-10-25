Param(
  [string]$OutFile = "estructura.txt",
  [string[]]$Exclude = @("node_modules", ".git", "dist", "build", ".vscode", "coverage", "__pycache__", "*.pyc", ".venv")
)

function Write-Tree($path, $prefix = "", $isLast = $true) {
    $items = Get-ChildItem $path -Force | Where-Object {
        $shouldInclude = $true
        foreach ($e in $Exclude) {
            if ($_.Name -like $e -or $_.FullName -like "*\$e*") { 
                $shouldInclude = $false
                break
            }
        }
        return $shouldInclude
    } | Sort-Object @{Expression = {$_.PSIsContainer}; Descending = $true}, Name

    $count = $items.Count
    $i = 0
    
    foreach ($item in $items) {
        $i++
        $isLastItem = ($i -eq $count)
        
        if ($item.PSIsContainer) {
            Add-Content $OutFile ($prefix + (if ($isLastItem) { "└── " } else { "├── " }) + "[DIR] " + $item.Name)
            Write-Tree $item.FullName ($prefix + (if ($isLastItem) { "    " } else { "│   " })) $isLastItem
        } else {
            Add-Content $OutFile ($prefix + (if ($isLastItem) { "└── " } else { "├── " }) + $item.Name)
        }
    }
}

# Limpiar archivo y escribir raíz
Clear-Content $OutFile -ErrorAction SilentlyContinue
$rootPath = Get-Location
$rootName = Split-Path $rootPath -Leaf
Add-Content $OutFile $rootName
Write-Tree "."
Write-Host "✅ Estructura exportada en: $((Get-Location).Path)\$OutFile"
Write-Host "📊 Para ver el archivo: code $OutFile"
