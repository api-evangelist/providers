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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/applied-biosystems/security/applied-biosystems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/applied-biosystems-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.thermofisher.com/blog/
- group: company
  title: ''
  type: Website
  url: https://www.thermofisher.com/us/en/home/brands/applied-biosystems.html
created: '2026-07-17'
description: Applied Biosystems is a life-sciences instrumentation brand now part of Thermo Fisher Scientific, known for genetic analysis and applied genomics platforms including real-time and end-point PCR (QuantStudio, StepOne, ViiA 7, ProFlex), Sanger capillary-electrophoresis sequencing (SeqStudio, 3500/3730 Genetic Analyzers), and mass spectrometry. Its software surface is delivered through Thermo Fisher Connect, a cloud platform for storing, analyzing, and sharing instrument data with Applied Biosystems qPCR and Sanger secondary-analysis modules, the Cloud Connect Utility for uploading data from non-cloud-enabled instruments, and the Instrument Connect remote-monitoring app. Applied Biosystems does not publish a standalone public developer API, OpenAPI specification, or SDK program; its programmatic footprint is instrument-connectivity and cloud analysis rather than a hosted web API. This profile was surfaced as a VC-portfolio lead and enriched with verified company identity only.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/applied-biosystems.png
layout: provider
modified: '2026-10-06'
name: Applied Biosystems
nav: Providers
network: true
overview: 'Applied Biosystems is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Genomics, PCR, and Sequencing.


  Applied Biosystems'' developer surface includes engineering blog and 2 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 6.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.59
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 4.6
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
screenshot: https://apis.io/screenshots/applied-biosystems/applied-biosystems-2026-07-25T200738.png
security:
- kind: domain-security
  name: Applied Biosystems Domain Security
  slug: applied-biosystems-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: applied-biosystems
tags:
- Company
- Life Sciences
- Genomics
- PCR
- Sequencing
- Laboratory Instruments
- Scientific Software
- Thermo Fisher Scientific
website: https://www.thermofisher.com/us/en/home/brands/applied-biosystems.html
---
