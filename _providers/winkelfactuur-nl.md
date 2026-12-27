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
  href: https://artifacts.apis.io/winkelfactuur-nl/security/winkelfactuur-nl-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/winkelfactuur-nl-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/winkelfactuur-nl/llms/winkelfactuur-nl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/winkelfactuur-nl-llms.txt
- group: auth
  href: https://artifacts.apis.io/winkelfactuur-nl/well-known/winkelfactuur-nl-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/winkelfactuur-nl-security.txt
- group: auth
  href: https://artifacts.apis.io/winkelfactuur-nl/well-known/winkelfactuur-nl-dash-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/winkelfactuur-nl-dash-security.txt
- group: auth
  href: https://artifacts.apis.io/winkelfactuur-nl/well-known/winkelfactuur-nl-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/winkelfactuur-nl-api-security.txt
- group: agent
  href: https://artifacts.apis.io/winkelfactuur-nl/well-known/winkelfactuur-nl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/winkelfactuur-nl-well-known.yml
- group: other
  href: https://artifacts.apis.io/winkelfactuur-nl/hosts/winkelfactuur-nl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/winkelfactuur-nl-hosts.yml
- group: other
  href: https://artifacts.apis.io/winkelfactuur-nl/vendors/winkelfactuur-nl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/winkelfactuur-nl-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.winkelfactuur.nl/nl/
- group: company
  title: ''
  type: Newsroom
  url: https://winkelfactuur.nl/nl/press/
- group: start
  title: ''
  type: Login
  url: https://dash.winkelfactuur.nl/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/WinkelFactuur
- group: auth
  href: https://artifacts.apis.io/winkelfactuur-nl/security/winkelfactuur-nl-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/winkelfactuur-nl-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/winkelfactuur-nl/security/winkelfactuur-nl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/winkelfactuur-nl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://winkelfactuur.nl/
- group: start
  title: ''
  type: GettingStarted
  url: https://winkelfactuur.nl/nl/over-ons
- group: commercial
  title: ''
  type: Pricing
  url: https://winkelfactuur.nl/nl/abonnementen/
- group: company
  title: ''
  type: Blog
  url: https://winkelfactuur.nl/nl/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://winkelfactuur.nl/nl/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://winkelfactuur.nl/nl/voorwaarden
coverage:
  checked: '2026-11-28'
  detail: Documentation pages and OpenAPI endpoints return 404, providing no machine‑readable API specification.
  evidence:
  - status: 404
    url: https://api.winkelfactuur.nl/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Winkelfactuur is a cloud‑based invoicing platform that automates billing for marketplace sellers on bol.com, Amazon, Shopify and WooCommerce. It offers features such as automated invoice generation, credit note handling, tax calculation, UBL validation, and PDF conversion. The service is provided by For Kıvanç Bilişim Ev Dekorasyon Dış Ticaret San. ve Tic. Ltd. Şti. in Turkey and Neovant B.V. in the Netherlands, serving European e‑commerce businesses.
image: https://winkelfactuur.nl/images/og-image.png
layout: provider
modified: '2026-11-28'
name: Winkelfactuur
nav: Providers
network: true
overview: 'Winkelfactuur is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Invoicing, E-Commerce, Automation, Marketplace, and Europe.


  Winkelfactuur''s developer surface includes support, getting-started guide, pricing, engineering blog, and 16 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 20.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 19.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.63
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 67.9
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Winkelfactuur Domain Security
  slug: winkelfactuur-nl-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Winkelfactuur Vulnerability Disclosure
  slug: winkelfactuur-nl-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: winkelfactuur-nl
tags:
- Invoicing
- E-Commerce
- Automation
- Marketplace
- Europe
website: https://winkelfactuur.nl/
---
