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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/konux/security/konux-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/konux-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/konux/well-known/konux-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/konux-security.txt
- group: agent
  href: https://artifacts.apis.io/konux/well-known/konux-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/konux-well-known.yml
- group: other
  href: https://artifacts.apis.io/konux/hosts/konux-hosts.yml
  title: ''
  type: Hosts
  url: hosts/konux-hosts.yml
- group: other
  href: https://artifacts.apis.io/konux/vendors/konux-vendors.yml
  title: ''
  type: Vendors
  url: vendors/konux-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://konux.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://konux.com/blog/
- group: auth
  href: https://artifacts.apis.io/konux/security/konux-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/konux-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/konux/security/konux-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/konux-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://konux.com/
coverage:
  checked: '2026-12-05'
  detail: Konux website provides no public API documentation or machine‑readable contracts.
  evidence:
  - status: 200
    url: https://konux.com/
  reason: no-developer-program
  state: none
created: '2026-12-05'
description: KONUX GmbH provides AI‑driven predictive maintenance, network usage and traffic monitoring solutions for railway infrastructure. By leveraging data science and machine learning, KONUX helps rail operators improve asset reliability, reduce downtime, and increase sustainability. The company offers sensor‑based monitoring, analytics platforms, and consulting services to modernize rail systems worldwide.
layout: provider
modified: '2026-12-05'
name: KONUX
nav: Providers
network: true
overview: 'KONUX is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Railway, Predictive Maintenance, and Data Science.


  KONUX''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    base: 8.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.06
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/konux/konux-2026-12-08T223329.png
security:
- kind: domain-security
  name: KONUX Domain Security
  slug: konux-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: KONUX Vulnerability Disclosure
  slug: konux-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: konux
tags:
- Company
- Artificial Intelligence
- Railway
- Predictive Maintenance
- Data Science
website: https://konux.com/
---
