---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - apis
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: 'Web-based access to imaging studies, series, and instances using the DICOM standard''s RESTful services - QIDO-RS (query), WADO-RS (retrieve), and STOW-RS (store). Sectra''s enterprise imaging platform '
  name: Sectra DICOMweb API
  provenance: modeled
  slug: sectra-imaging-dicomweb-api
- description: HL7 v2 messaging interface for exchanging orders, scheduling, worklist, and results/reports between Sectra PACS/RIS and surrounding EMR/RIS systems. This is a message-based (typically MLLP/HL7 v2) int
  name: Sectra HL7 Integration Interface
  provenance: modeled
  slug: sectra-imaging-hl7-integration-interface
- description: 'Clinical context synchronization using the FHIRcast standard, which Sectra helped originate (with Epic) and for which Sectra published the first open-source sandbox and reference implementation under '
  name: Sectra FHIRcast Interface
  provenance: modeled
  slug: sectra-imaging-fhircast-interface
- description: Web Content API for embedding third-party web content, results, and applications into the Sectra diagnostic viewer in patient/study context, and for launching Sectra in context from other systems. Thi
  name: Sectra Web Content API
  provenance: modeled
  slug: sectra-imaging-web-content-api
- description: IHE Cross-Enterprise Document Sharing (XDS/XDS-I) interface for registering, querying, and retrieving imaging documents and manifests across enterprise boundaries. A profile-based interoperability int
  name: Sectra IHE XDS Interface
  provenance: modeled
  slug: sectra-imaging-xds-interface
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/sectra-imaging/security/sectra-imaging-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sectra-imaging-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sectra-imaging/security/sectra-imaging-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sectra-imaging-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sectra
- group: company
  title: ''
  type: Website
  url: https://sectra.com/
- group: company
  title: ''
  type: Website
  url: https://medical.sectra.com/
- group: docs
  title: ''
  type: Documentation
  url: https://medical.sectra.com/solutionarea/enterprise-imaging-platform/
- group: docs
  title: ''
  type: Documentation
  url: https://amplifiermarketplace.sectra.com/
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/fhircast
created: '2026-07-05'
description: Sectra is a Swedish medical technology company providing an enterprise imaging platform (PACS/VNA) for radiology, pathology, cardiology, orthopaedics, and other -ologies. Integration is delivered through established healthcare interoperability standards rather than a single open developer API - DICOM and DICOMweb for imaging, HL7 for orders/results messaging, IHE XDS for cross-enterprise document sharing, FHIR/FHIRcast for clinical context synchronization, and a Web Content API for embedding third-party content and applications into the diagnostic viewer. AI and third-party applications integrate through the Sectra Amplifier Marketplace / Amplifier Services ecosystem. Sectra's API and integration surface is partner- and customer-gated (deployed per-site, no public self-service developer portal); the API entries below are honestly modeled from Sectra's documented standards and interfaces, not scraped from an open OpenAPI catalog. Sectra also authored the first open-source FHIRcast
  sandbox and reference implementation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sectra-imaging.png
layout: provider
modified: '2026-07-25'
name: Sectra
nav: Providers
network: true
overview: 'Sectra is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Medical Imaging, Enterprise Imaging, PACS, VNA, and Radiology.


  Sectra''s developer surface includes documentation and 7 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.2
      facet: regulatory
      mean: 12.1
      score: 13.4
      weight: 0.15
    base: 9.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.16
  coverage:
    artifact_dirs: 4
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 62.5
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 10.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sectra-imaging/sectra-imaging-2026-09-02T154711.png
security:
- kind: domain-security
  name: Sectra Domain Security
  slug: sectra-imaging-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Sectra Vulnerability Disclosure
  slug: sectra-imaging-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sectra-imaging
tags:
- Medical Imaging
- Enterprise Imaging
- PACS
- VNA
- Radiology
- Pathology
- Healthcare
- DICOM
- DICOMweb
- HL7
- FHIR
- FHIRcast
- IHE XDS
- Interoperability
- Partner API
- Sweden
website: https://sectra.com/
---
