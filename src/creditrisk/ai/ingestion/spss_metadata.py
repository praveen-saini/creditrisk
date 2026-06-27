import pyreadstat

def load_spss_metadata(path):

    _, meta = pyreadstat.read_sav(
        str(path),
        metadataonly=True
    )

    return meta