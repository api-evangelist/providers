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
  href: https://artifacts.apis.io/myria/hosts/myria-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/myria-hosts.yml
- group: other
  href: https://artifacts.apis.io/myria/vendors/myria-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/myria-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://the.blue/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://the.blue/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://dev.myria.us/
- group: auth
  href: https://artifacts.apis.io/myria/security/myria-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/myria-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://myria.us
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://myria.us
  reason: no-developer-program
  state: none
created: '2026-12-22'
description: Myria is a technology startup focused on building a private, invitation‑only network that connects high‑net‑worth individuals and elite businesses. The platform offers curated experiences, relationship management tools, and ultra‑loyalty programs that enable members to access exclusive opportunities and services not available through conventional channels. By leveraging a combination of software, services, and a highly vetted community, Myria aims to facilitate high‑value transactions and connections among the world’s most successful people.
image: https://cdn.prod.website-files.com/6735069d2ef012c01d64160f/69b9c7ad92c652925f5bcb58_the-blue-open-graph-compressed.jpg
layout: provider
modified: '2026-12-22'
name: Myria
nav: Providers
network: true
overview: 'Myria is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Private Network, High Net Worth, Elite Business, and Invitation-Only.


  Myria''s developer surface includes documentation and 6 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 10.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.26
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 0.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Myria Domain Security
  slug: myria-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: myria
tags:
- Company
- Private Network
- High Net Worth
- Elite Business
- Invitation-Only
website: https://myria.us
---
