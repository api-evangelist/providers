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
  href: https://artifacts.apis.io/ksl/well-known/ksl-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ksl-www-security.txt
- group: other
  href: https://artifacts.apis.io/ksl/vendors/ksl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ksl-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ksl/security/ksl-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ksl-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/ksl/llms/ksl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ksl-llms.txt
- group: auth
  href: https://artifacts.apis.io/ksl/well-known/ksl-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ksl-security.txt
- group: auth
  href: https://artifacts.apis.io/ksl/well-known/ksl-ksl-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ksl-ksl-security.txt
- group: agent
  href: https://artifacts.apis.io/ksl/well-known/ksl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ksl-well-known.yml
- group: other
  href: https://artifacts.apis.io/ksl/hosts/ksl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ksl-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://support.ksl.com/hc/en-us
- group: company
  title: ''
  type: Newsroom
  url: https://www.ksl.com/news/apps
- group: auth
  href: https://artifacts.apis.io/ksl/security/ksl-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ksl-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ksl/security/ksl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ksl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cars.ksl.com/
coverage:
  checked: '2026-11-16'
  detail: Documentation pages return HTML without machine‑readable specs.
  evidence:
  - status: 200
    url: https://support.ksl.com/hc/en-us
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-16'
description: KSL Cars operates an online marketplace for buying and selling new and used vehicles, primarily serving the Utah region. The platform offers searchable listings, AI‑assisted photo and spec generation, and tools for private sellers and dealers to list vehicles quickly. It includes features such as price filters, vehicle type categories, and integrated financing options through partners.
image: https://cars.ksl.com/opengraph-image
layout: provider
modified: '2026-11-16'
name: KSL Cars
nav: Providers
network: true
overview: 'KSL Cars is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Used Cars, New Cars, Vehicle Listings, Utah, and Car Buying.


  KSL Cars'' developer surface includes support and 12 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 8.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.7
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 4.7
    discoverability: 67.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ksl/ksl-2026-12-08T223518.png
security:
- kind: domain-security
  name: KSL Cars Domain Security
  slug: ksl-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: KSL Cars Vulnerability Disclosure
  slug: ksl-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ksl
tags:
- Used Cars
- New Cars
- Vehicle Listings
- Utah
- Car Buying
website: https://cars.ksl.com/
---
