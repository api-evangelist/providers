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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Renovate America provides information on HERO financing programs for local governments and property owners.
  name: Getting Started
  slug: getting-started
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/renovate-america/hosts/renovate-america-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/renovate-america-hosts.yml
- group: other
  href: https://artifacts.apis.io/renovate-america/vendors/renovate-america-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/renovate-america-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.renovateamerica.com/terms-conditions
- group: operate
  title: ''
  type: Support
  url: https://www.renovateamerica.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.renovateamerica.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.renovateamerica.com/news
- group: start
  title: ''
  type: Login
  url: https://www.renovateamerica.com/Site/Login
- group: other
  title: ''
  type: Leadership
  url: https://www.renovateamerica.com/about/leadership
- group: company
  title: ''
  type: Blog
  url: https://www.renovateamerica.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.renovateamerica.com/program/getting-started
- group: auth
  href: https://artifacts.apis.io/renovate-america/security/renovate-america-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/renovate-america-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.renovateamerica.com/
coverage:
  checked: '2026-12-20'
  detail: Getting Started page provides API information but no machine‑readable OpenAPI/AsyncAPI spec is available.
  evidence:
  - status: 403
    url: https://api.renovateamerica.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Renovate America provides financing solutions for homeowners undertaking renovation projects, offering loans and credit options to improve homes, increase energy efficiency, and enhance property value. The company partners with contractors and manufacturers, delivering flexible payment plans and supporting local job creation while promoting sustainable, energy‑saving upgrades across the United States.
layout: provider
modified: '2026-12-20'
name: Renovate America
nav: Providers
network: true
overview: 'Renovate America is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Home Improvement, Lending, Mortgage, and Renovation.


  Renovate America''s developer surface includes support, engineering blog, getting-started guide, and 9 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 14.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.82
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 57.1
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
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Renovate America Domain Security
  slug: renovate-america-domain-security
  summary_line: TLSv1.3
slug: renovate-america
tags:
- Finance
- Home Improvement
- Lending
- Mortgage
- Renovation
website: https://www.renovateamerica.com/
---
