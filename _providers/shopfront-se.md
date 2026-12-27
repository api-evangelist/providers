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
- description: ShopFront provides a private invitation‑only API for managing Google Business Profiles, but no public machine‑readable contract was found.
  name: ShopFront API
  slug: shopfront-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/shopfront-se/security/shopfront-se-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/shopfront-se-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/shopfront-se/well-known/shopfront-se-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/shopfront-se-security.txt
- group: agent
  href: https://artifacts.apis.io/shopfront-se/well-known/shopfront-se-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shopfront-se-well-known.yml
- group: other
  href: https://artifacts.apis.io/shopfront-se/hosts/shopfront-se-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shopfront-se-hosts.yml
- group: other
  href: https://artifacts.apis.io/shopfront-se/vendors/shopfront-se-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shopfront-se-vendors.yml
- group: auth
  href: https://artifacts.apis.io/shopfront-se/security/shopfront-se-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/shopfront-se-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/shopfront-se/security/shopfront-se-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shopfront-se-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shopfront.se/
coverage:
  checked: '2026-11-24'
  detail: The main site requires an access code and serves only HTML, with no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://shopfront.se/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-24'
description: ShopFront is a Swedish-based service that helps municipalities and businesses manage their Google Business Profiles across multiple locations. It offers a private, invitation‑only platform where owners retain control of their data while ShopFront provides paid management services. The site explains data handling, privacy, and contact processes, and emphasizes compliance with GDPR and Swedish regulations.
layout: provider
modified: '2026-11-24'
name: ShopFront
nav: Providers
network: true
overview: ShopFront is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 16
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 5.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.59
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ShopFront Domain Security
  slug: shopfront-se-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ShopFront Vulnerability Disclosure
  slug: shopfront-se-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: shopfront-se
tags:
- Company
website: https://shopfront.se/
---
