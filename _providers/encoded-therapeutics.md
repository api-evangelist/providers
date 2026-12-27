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
  href: https://artifacts.apis.io/encoded-therapeutics/security/encoded-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/encoded-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://encoded.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://encoded.com/feed/
- group: company
  title: ''
  type: Website
  url: https://encoded.com
created: '2026-07-17'
description: Encoded Therapeutics is a clinical-stage biopharmaceutical company developing next-generation gene therapies for neurological disorders, translating precision genetic science into transformative genetic medicines. Its Genetic Medicines Product Engine supports a pipeline led by ETX101, an investigational AAV gene therapy for SCN1A-positive Dravet Syndrome, alongside additional research programs. Backed by GV, Menlo Ventures, and SoftBank Vision Fund, the company is added to the API Evangelist network as a life-sciences profile. As a clinical-stage therapeutics company it publishes no public developer API, SDK, or developer portal; this profile captures its identity for the network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/encoded-therapeutics.png
layout: provider
modified: '2026-10-06'
name: Encoded Therapeutics
nav: Providers
network: true
overview: 'Encoded Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Gene Therapy, Biotechnology, and Genetic Medicine.


  Encoded Therapeutics'' developer surface includes engineering blog and 3 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.87
  coverage:
    artifact_dirs: 6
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.9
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
screenshot: https://apis.io/screenshots/encoded-therapeutics/encoded-therapeutics-2026-07-25T213301.png
security:
- kind: domain-security
  name: Encoded Therapeutics Domain Security
  slug: encoded-therapeutics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: encoded-therapeutics
tags:
- Company
- Life Sciences
- Gene Therapy
- Biotechnology
- Genetic Medicine
- Neurology
- Pharmaceuticals
website: https://encoded.com
---
