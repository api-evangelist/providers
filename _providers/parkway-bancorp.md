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
  href: https://artifacts.apis.io/parkway-bancorp/hosts/parkway-bancorp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/parkway-bancorp-hosts.yml
- group: other
  href: https://artifacts.apis.io/parkway-bancorp/vendors/parkway-bancorp-vendors.yml
  title: ''
  type: Vendors
  url: vendors/parkway-bancorp-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.parkwaybank.com/terms-of-use.html
- group: auth
  title: ''
  type: Security
  url: https://www.parkwaybank.com/education/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.parkwaybank.com/_/kcms-doc/1232/47430/Privacy_Policy.pdf
- group: auth
  href: https://artifacts.apis.io/parkway-bancorp/security/parkway-bancorp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parkway-bancorp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.parkwaybank.com
coverage:
  checked: '2026-12-18'
  detail: The public website provides no developer or API documentation and no machine‑readable spec could be found.
  evidence:
  - status: 200
    url: https://www.parkwaybank.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-18'
description: Parkway Bancorp is a community-focused financial institution offering personal and business banking services across the Chicago and Phoenix regions. The bank provides a range of products including checking, savings, loans, and treasury management, emphasizing local community support and modern digital banking experiences. Through its online presence, Parkway Bank shares information about rates, locations, and services, aiming to serve both individual and commercial customers with accessible banking solutions.
layout: provider
modified: '2026-12-18'
name: Parkway Bancorp
nav: Providers
network: true
overview: Parkway Bancorp is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Banking, Community, Financial Services, Chicago, and Phoenix.
random_paper: 33
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 20.4
      score: 13.2
      weight: 0.15
    base: 9.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.02
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 13.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Parkway Bancorp Domain Security
  slug: parkway-bancorp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: parkway-bancorp
tags:
- Banking
- Community
- Financial Services
- Chicago
- Phoenix
website: https://www.parkwaybank.com
---
