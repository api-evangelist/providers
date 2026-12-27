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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/spice-data/hosts/spice-data-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/spice-data-hosts.yml
- group: other
  href: https://artifacts.apis.io/spice-data/vendors/spice-data-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/spice-data-vendors.yml
- group: auth
  href: https://artifacts.apis.io/spice-data/security/spice-data-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spice-data-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spicedata.com/
created: '2026-12-23'
description: Spice Data provides restaurant data for the enterprise, supplying structured data about restaurants to large corporate customers. The company is operated by Pepper API, Inc. (the legal entity named in the footer of spicedata.com), is based in San Francisco, was founded in 2019 and went through the Y Combinator Summer 2019 batch. Its public website is a single landing page with an email contact, and it publishes no public developer documentation or API reference.
image: https://spicedata.com/assets/apple-touch-icon.png
layout: provider
modified: '2026-12-23'
name: Spice Data
nav: Providers
network: true
overview: Spice Data is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Restaurant, Restaurant Data, Data, and Enterprise.
plans:
- name: Spice Data Plans Pricing
  plan_count: 0
  slug: spice-data-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: Spice Data Rate Limits
  slug: spice-data-rate-limits
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.72
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Spice Data Domain Security
  slug: spice-data-domain-security
  summary_line: TLSv1.3 · DMARC
slug: spice-data
tags:
- Company
- Restaurant
- Restaurant Data
- Data
- Enterprise
- Data Licensing
- Y Combinator
website: https://spicedata.com/
---
