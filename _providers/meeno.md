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
  href: https://artifacts.apis.io/meeno/hosts/meeno-hosts.yml
  title: ''
  type: Hosts
  url: hosts/meeno-hosts.yml
- group: other
  href: https://artifacts.apis.io/meeno/vendors/meeno-vendors.yml
  title: ''
  type: Vendors
  url: vendors/meeno-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://blog.meeno.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://blog.meeno.com/
- group: auth
  href: https://artifacts.apis.io/meeno/security/meeno-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meeno-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://meeno.com/
coverage:
  checked: '2026-10-23'
  detail: No OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL specifications were discoverable on the website.
  evidence:
  - status: 200
    url: https://meeno.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-23'
description: 'Meeno is a company surfaced via the API Evangelist harvest backlog (source: vc-portfolio; backed by sequoia-capital) and added to the network as a stub for full-pipeline profiling.'
image: https://meeno.com/opengraph-image.jpg?bf0c8647f6e28994
layout: provider
modified: '2026-10-23'
name: Meeno
nav: Providers
network: true
overview: 'Meeno is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Meeno''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.05
      facet: regulatory
      mean: 15.1
      score: 8.1
      weight: 0.15
    base: 5.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.15
  coverage:
    artifact_dirs: 9
    catalog_earned: 17.0
    catalog_earned_first_party: 0.0
    catalog_gap: 98.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 30.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/meeno/meeno-2026-11-03T135433.png
security:
- kind: domain-security
  name: Meeno Domain Security
  slug: meeno-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: meeno
tags:
- Company
website: https://meeno.com/
---
