---
access_model:
  confidence: low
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
api_count: 0
artifact_total: 19
common:
- group: auth
  href: https://artifacts.apis.io/bio-rad-laboratories/security/bio-rad-laboratories-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bio-rad-laboratories-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Bio-Rad-Laboratories
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bio-rad
- group: company
  title: ''
  type: Website
  url: https://www.bio-rad.com
- group: start
  title: ''
  type: Portal
  url: https://www.bio-rad.com
created: '2025-01-01'
description: Bio-Rad Laboratories is a global leader in developing and manufacturing a wide range of products for the life science research and clinical diagnostic markets, including instruments, reagents, consumables, software, and services. Founded in 1952, Bio-Rad serves scientists in genomics, proteomics, cell biology, quality control, and clinical diagnostics with products like real-time PCR systems, western blotting instruments, flow cytometers, and digital PCR.
features:
- description: CFX Opus and CFX Duet real-time PCR instruments for gene expression and genotyping.
  name: Real-Time PCR Systems
- description: QX600 and QX200 Droplet Digital PCR systems for absolute quantification.
  name: Digital PCR (ddPCR)
- description: ChemiDoc imaging systems and Trans-Blot turbo transfer for protein analysis.
  name: Western Blotting
- description: ZE5 cell analyzer and S3e cell sorter for high-throughput cell analysis.
  name: Flow Cytometry
- description: Gel electrophoresis systems for DNA, RNA, and protein separation.
  name: Electrophoresis
- description: Bio-Plex multiplex immunoassay systems for protein quantification.
  name: ELISA and Immunoassays
- description: TC20 automated cell counters and cell culture media and reagents.
  name: Cell Culture
- description: D-10 hemoglobin testing system and quality controls for clinical laboratories.
  name: Clinical Diagnostics
- description: CFX Maestro, Bio-Plex Manager, and ChromLab software for instrument data analysis.
  name: Informatics Software
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bio-rad-laboratories.png
integrations:
- description: Bio-Rad instruments integrate with Laboratory Information Management Systems via data export.
  name: LIMS Systems
- description: Bio-Rad Connect cloud platform for remote instrument monitoring and data management.
  name: Cloud Data Analysis
- description: Clinical diagnostic instruments connect to hospital EHR and LIS systems.
  name: EHR Systems
layout: provider
modified: '2026-04-21'
name: Bio-Rad Laboratories
nav: Providers
network: true
overview: 'Bio-Rad Laboratories is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Life Sciences, Diagnostics, Biotechnology, Research, and Clinical.


  Bio-Rad Laboratories'' developer surface includes developer portal and 4 more developer resources.'
press:
- date: ''
  title: Bio-Rad Extends Range of Foresight Pro Prepacked ...
  url: https://www.the-scientist.com/bio-rad-extends-range-of-foresight-pro-prepacked-chromatography-columns-for-biotherapeutic-production-72452
- date: ''
  title: 📢 Bio-Rad Announces Offer to Acquire Stilla Technologies ...
  url: https://www.facebook.com/biorad/posts/-bio-rad-announces-offer-to-acquire-stilla-technologies-read-the-full-press-rele/1177841721017902/
- date: ''
  title: Activist Elliott Builds Big Stake in Life-Science Tools ...
  url: https://www.wsj.com/business/deals/activist-elliott-builds-big-stake-in-life-science-tools-supplier-bio-rad-c99b23fa
- date: ''
  title: Bio-Rad Laboratories, Inc. Q4 2025 Earnings Call Summary
  url: https://finance.yahoo.com/news/bio-rad-laboratories-inc-q4-133000246.html
- date: ''
  title: 'Huge Sartorius loss drives Bio-Rad (NYSE: BIO) Q1 2026 ...'
  url: https://www.stocktitan.net/sec-filings/BIO/10-q-bio-rad-laboratories-inc-quarterly-earnings-report-f49d8af29bd4.html
random_paper: 2
score:
  band: minimal
  composite: 5.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 7.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.89
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 5.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bio-rad-laboratories/bio-rad-laboratories-2026-10-11T183034.png
security:
- kind: domain-security
  name: Bio-Rad Laboratories Domain Security
  slug: bio-rad-laboratories-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bio-rad-laboratories
tags:
- Life Sciences
- Diagnostics
- Biotechnology
- Research
- Clinical
- Genomics
- Proteomics
- PCR
- Fortune 1000
use_cases:
- description: PCR, qPCR, and ddPCR for gene expression, SNP genotyping, and copy number variation.
  name: Genomics Research
- description: Western blotting, ELISA, and multiplex immunoassay for protein study.
  name: Proteomics Analysis
- description: Hemoglobin A1c, blood typing, and quality control for clinical diagnostics.
  name: Clinical Laboratory Testing
- description: Flow cytometry and cell imaging for cell sorting and phenotyping.
  name: Cell Biology
- description: Digital PCR for detecting rare mutations in circulating tumor DNA.
  name: Liquid Biopsy
- description: Analytical instruments and quality controls for biopharmaceutical manufacturing QC.
  name: Bioprocess Monitoring
website: https://www.bio-rad.com
---
