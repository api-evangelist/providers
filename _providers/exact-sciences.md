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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/exact-sciences/security/exact-sciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exact-sciences-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/exact-sciences
- group: company
  title: ''
  type: Website
  url: https://www.exactsciences.com
- group: other
  title: ''
  type: Labs
  url: https://www.exactlabs.com
- group: learn
  title: ''
  type: Academy
  url: https://www.exactsciences.com/exactacademy
- group: company
  title: ''
  type: Blog
  url: https://www.exactsciences.com/news-events/press-releases
created: '2026-05-04'
description: Exact Sciences is a molecular diagnostics company and a Fortune 1000 firm best known for the Cologuard colorectal cancer screening test and the Oncotype DX family of cancer tests. The company develops, manufactures, and markets laboratory-based screening and precision oncology tests delivered to patients and providers through its Exact Labs operations. Exact Sciences does not publish a public developer portal or external API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/exact-sciences.png
layout: provider
modified: '2026-05-04'
name: Exact Sciences
nav: Providers
network: true
overview: 'Exact Sciences is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Diagnostics, Cancer Testing, and Genomics.


  Exact Sciences'' developer surface includes academy / training, engineering blog, and 4 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 1.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 3.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.85
  coverage:
    artifact_dirs: 6
    catalog_earned: 19.0
    catalog_earned_first_party: 0.0
    catalog_gap: 96.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 33.9
    operational_transparency: 0.0
  previous_composite: 1.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/exact-sciences/exact-sciences-2026-06-20T180920.png
security:
- kind: domain-security
  name: Exact Sciences Domain Security
  slug: exact-sciences-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: exact-sciences
tags:
- Healthcare
- Diagnostics
- Cancer Testing
- Genomics
website: https://www.exactsciences.com
---
