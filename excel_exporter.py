def export_to_excel(df, output_path):
    """Export the cleaned DataFrame to an Excel file."""
    
    df.to_excel(output_path, index=False)

    print(f"Excel file created successfully: {output_path}")