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
- description: API for Franzy franchise marketplace platform
  name: Franzy API
  slug: franzy-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/franzy/hosts/franzy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/franzy-hosts.yml
- group: other
  href: https://artifacts.apis.io/franzy/vendors/franzy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/franzy-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://franzy.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://franzy.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://franzy.com/login
- group: company
  title: ''
  type: Blog
  url: https://franzy.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://franzy.com/onboarding
- group: docs
  title: ''
  type: Documentation
  url: https://help.franzy.com/
- group: auth
  href: https://artifacts.apis.io/franzy/security/franzy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/franzy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://franzy.com/
coverage:
  checked: '2026-12-02'
  detail: Onboarding page returns an error and docs are not machine‑readable
  evidence:
  - status: error
    url: https://franzy.com/onboarding
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-02'
description: Franzy is a franchise marketplace platform that helps users discover, compare, and purchase franchise opportunities across various industries. It provides tools for brand owners to list their franchises and for prospective franchisees to research options, view detailed financials, and connect with franchisors. The service includes a searchable database, matching algorithms, and support resources to guide users through the franchising process.
image: https://franzy.com/assets/images/franzy-seo.png
layout: provider
modified: '2026-12-02'
name: Franzy
nav: Providers
network: true
overview: 'Franzy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Franchise, Marketplace, Business, and Opportunities.


  Franzy''s developer surface includes engineering blog, getting-started guide, documentation, and 7 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 14.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.06
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/franzy/franzy-2026-12-08T210718.png
security:
- kind: domain-security
  name: Franzy Domain Security
  slug: franzy-domain-security
  summary_line: TLSv1.3 · DMARC
slug: franzy
tags:
- Company
- Franchise
- Marketplace
- Business
- Opportunities
website: https://franzy.com/
---
