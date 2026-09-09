# Data Licensing

## TfL source data

The source monitoring data used by this project were obtained from Transport
for London's public cycling/open-data service.

As checked on 9 September 2026, TfL's Transport Data Service licence permits
copying, publishing, distributing, transmitting and adapting the Information,
including commercial and non-commercial reuse, subject to the licence
conditions.

Current terms:

https://tfl.gov.uk/corporate/terms-and-conditions/transport-data-service

The cycling-data service identifies its public data as TfL open data subject
to those terms:

https://cycling.data.tfl.gov.uk/

## Required attribution

Where TfL Information is reused, the repository must include:

"Powered by TfL Open Data"

TfL's current licence also requires the following source-data attribution:

"Contains OS data © Crown copyright and database rights 2016"

and:

"Geomni UK Map data © and database rights [2019]"

## Branding and endorsement

This project is independent.

It must not imply official TfL status, sponsorship or endorsement.

TfL logos, trademarks and other protected branding are not licensed for
unrestricted reuse merely because the underlying open data are reusable.

## Repository distribution choice

Although the current TfL licence permits redistribution subject to its
conditions, this repository intentionally does not version the large raw
quarterly source CSV files.

This is a repository-size and provenance decision, not a claim that raw-data
redistribution is prohibited.

Instead the repository retains:

- source identification;
- acquisition location;
- the frozen source-file list;
- SHA-256 hashes for every raw analytical input;
- scripts that reconstruct derived analytical outputs from the source files.

See:

- `01_Source/COUNT_FILE_SHA256.txt`
- `00_Control/ANALYTICAL_FILE_SHA256.txt`
- `05_Output/REPRODUCIBILITY_MANIFEST.md`

## Licence-date boundary

TfL states that its Transport Data Service licence may be revised.

Anyone redistributing or reusing TfL data should therefore check the current
terms at the time of reuse.
