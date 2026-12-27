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
- group: other
  href: https://artifacts.apis.io/directbiologics/hosts/directbiologics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/directbiologics-hosts.yml
- group: other
  href: https://artifacts.apis.io/directbiologics/vendors/directbiologics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/directbiologics-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.directbiologics.com/Privacy.pdf
- group: auth
  href: https://artifacts.apis.io/directbiologics/security/directbiologics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/directbiologics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.directbiologics.com
- group: other
  href: https://artifacts.apis.io/directbiologics/privacy/directbiologics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/directbiologics-privacy-policy.yml
coverage:
  checked: '2026-10-23'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found on api.directbiologics.com or docs host.
  evidence:
  - status: 0
    url: https://api.directbiologics.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-23'
description: Direct Biologics advances research in biologics through its Natural Intelligence® platform, leveraging naturally derived biological systems and processes to develop therapeutic solutions. The company focuses on cellular communication complexity, integrating science, manufacturing, and clinical research to bring innovative biologic therapies to market.
image: https://abundant-hope-4646ef29ce.media.strapiapp.com/Extracellular_Vesicles_51ff1708ef.png
layout: provider
modified: '2026-10-23'
name: Directbiologics
nav: Providers
network: true
overview: Directbiologics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Therapeutics, Research, Clinical Trials, and Company.
random_paper: 30
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 7.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.29
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/directbiologics/directbiologics-2026-11-03T130743.png
security:
- kind: domain-security
  name: Directbiologics Domain Security
  slug: directbiologics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: directbiologics
tags:
- Biotechnology
- Therapeutics
- Research
- Clinical Trials
- Company
website: https://www.directbiologics.com
---
