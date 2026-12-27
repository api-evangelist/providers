---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    cli: false
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/amore-cloud/hosts/amore-cloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amore-cloud-hosts.yml
- group: auth
  href: https://artifacts.apis.io/amore-cloud/security/amore-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amore-cloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://amore.cloud/
coverage:
  checked: '2026-11-01'
  detail: The company provides consulting services and does not expose a public API.
  evidence:
  - status: 200
    url: https://amore.cloud/
  reason: not-a-software-company
  state: none
created: '2026-11-01'
description: Starberg & More Solutions AB is a Swedish IT consultancy specializing in AI services, system integrations, custom software development, and IT infrastructure. With over 20 years of experience, they help businesses automate processes, connect ERP, CRM and e‑commerce platforms, and build tailored web services and applications.
image: https://amore.cloud/img/logo.png
layout: provider
modified: '2026-11-01'
name: Starberg & More Solutions AB
nav: Providers
network: true
overview: Starberg & More Solutions AB is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include IT Consulting, Artificial Intelligence, Integration, Software Development, and Sweden.
random_paper: 32
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.43
  coverage:
    artifact_dirs: 19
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.4
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/amore-cloud/amore-cloud-2026-12-08T192142.png
security:
- kind: authentication
  name: Starberg & More Solutions AB Authentication
  slug: amore-cloud-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Starberg & More Solutions AB Domain Security
  slug: amore-cloud-domain-security
  summary_line: TLSv1.3 · DMARC
slug: amore-cloud
tags:
- IT Consulting
- Artificial Intelligence
- Integration
- Software Development
- Sweden
website: https://amore.cloud/
---
