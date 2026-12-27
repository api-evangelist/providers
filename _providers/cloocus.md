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
api_count: 1
apis:
- description: API for Cloocus cloud management services.
  name: Cloocus API
  slug: cloocus-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/cloocus/hosts/cloocus-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cloocus-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cloocus.com/privacy/
- group: auth
  href: https://artifacts.apis.io/cloocus/security/cloocus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloocus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cloocus.com
- group: other
  href: https://artifacts.apis.io/cloocus/privacy/cloocus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cloocus-privacy-policy.yml
coverage:
  checked: '2026-10-09'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract files were found on any discovered host.
  evidence:
  - status: DNS resolution failed
    url: https://api.cloocus.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-09'
description: Cloocus is a global cloud management services provider headquartered in Seoul, South Korea. It is a Microsoft Azure Expert MSP offering consulting, migration, managed services, data innovation, AI business solutions, and multi‑cloud operations across Azure, AWS, Google Cloud, and Naver Cloud. Founded in 2019, Cloocus serves enterprises with cloud strategy, implementation, and ongoing optimization.
image: https://www.cloocus.com/og.png
layout: provider
modified: '2026-10-09'
name: Cloocus
nav: Providers
network: true
overview: Cloocus is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud, MSP, Microsoft Azure, Multi-Cloud, and Artificial Intelligence.
random_paper: 0
score:
  band: minimal
  composite: 4.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 6.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.77
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 4.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cloocus/cloocus-2026-11-03T124455.png
security:
- kind: domain-security
  name: Cloocus Domain Security
  slug: cloocus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cloocus
tags:
- Cloud
- MSP
- Microsoft Azure
- Multi-Cloud
- Artificial Intelligence
website: https://www.cloocus.com
---
