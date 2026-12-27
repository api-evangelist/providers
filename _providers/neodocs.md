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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API for Neodocs services
  name: Neodocs GraphQL API
  slug: neodocs-graphql-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/neodocs/llms/neodocs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/neodocs-llms.txt
- group: agent
  href: https://artifacts.apis.io/neodocs/well-known/neodocs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/neodocs-well-known.yml
- group: other
  href: https://artifacts.apis.io/neodocs/hosts/neodocs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/neodocs-hosts.yml
- group: other
  href: https://artifacts.apis.io/neodocs/vendors/neodocs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/neodocs-vendors.yml
- group: auth
  href: https://artifacts.apis.io/neodocs/security/neodocs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neodocs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.neodocs.in
- group: company
  title: ''
  type: Blog
  url: https://neodocs.in/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://neodocs.in/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://neodocs.in/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://neodocs.in/
- group: operate
  title: ''
  type: Support
  url: https://neodocs.in/contact-us
created: '2026-12-23'
description: NeoDocs provides at‑home point‑of‑care testing solutions for health monitoring, including hemoglobin, kidney function, pregnancy, and other clinical biomarkers. Their smartphone‑enabled tests aim to deliver accurate, rapid results for users to track health conditions such as anemia, chronic kidney disease, and hormonal changes. The company emphasizes accessibility, clinical validation, and data privacy, offering a range of products like Hb tests, uACR urine tests, and fertility kits, supported by a user‑friendly web portal and extensive documentation.
layout: provider
modified: '2026-12-23'
name: Neodocs
nav: Providers
network: true
overview: 'Neodocs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Diagnostics, At-Home Testing, and Medical Devices.


  Neodocs'' developer surface includes engineering blog, documentation, support, and 8 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 13.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.98
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 69.6
    operational_transparency: 0.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Neodocs Domain Security
  slug: neodocs-domain-security
  summary_line: TLSv1.3 · HSTS
slug: neodocs
tags:
- Company
- Health
- Diagnostics
- At-Home Testing
- Medical Devices
website: https://www.neodocs.in
---
