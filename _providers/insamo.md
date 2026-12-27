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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/insamo/security/insamo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/insamo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://insamo.com/
created: '2026-07-17'
description: Insamo is a biotechnology company building membrane-permeable, orally available cyclic peptides that combine the binding affinity of antibodies with the pharmacology of small molecules for drug discovery. Its platform automates the design, synthesis, and testing of peptides at large scale and applies machine learning across vast chemical spaces to identify therapeutic candidates. Founded in February 2024 with $12M from Playground Global, venBio, and MRL Ventures Fund, the company operates from Berkeley, California and Chippendale, New South Wales, Australia. Insamo currently publishes no public developer or API surface; this profile tracks the company in the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/insamo.png
layout: provider
modified: '2026-07-19'
name: Insamo
nav: Providers
network: true
overview: Insamo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Engineered Biology, Biotechnology, Drug Discovery, and Peptides.
random_paper: 7
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.07
      facet: regulatory
      mean: 15.1
      score: 1.3
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.75
  coverage:
    artifact_dirs: 3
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 2.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/insamo/insamo-2026-07-25T222520.png
security:
- kind: domain-security
  name: Insamo Domain Security
  slug: insamo-domain-security
  summary_line: TLSv1.3 · HSTS
slug: insamo
tags:
- Company
- Engineered Biology
- Biotechnology
- Drug Discovery
- Peptides
- Machine Learning
- Therapeutics
website: https://insamo.com/
---
