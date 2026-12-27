---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
api_count: 1
apis:
- description: ePallet provides an online wholesale marketplace API (details not publicly documented).
  name: ePallet API
  slug: epallet-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/epallet/hosts/epallet-hosts.yml
  title: ''
  type: Hosts
  url: hosts/epallet-hosts.yml
- group: other
  href: https://artifacts.apis.io/epallet/vendors/epallet-vendors.yml
  title: ''
  type: Vendors
  url: vendors/epallet-vendors.yml
- group: auth
  href: https://artifacts.apis.io/epallet/security/epallet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/epallet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://epallet.com/
- group: operate
  title: ''
  type: Support
  url: https://epallet.com/help-center
- group: company
  title: ''
  type: Blog
  url: https://epallet.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://epallet.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://epallet.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://epallet.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://epallet.com/?epallet_signup=true
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Epallet
- group: other
  href: https://artifacts.apis.io/epallet/eligibility/epallet-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/epallet-eligibility.yml
coverage:
  checked: '2026-10-29'
  detail: The provider's website does not publish any machine‑readable OpenAPI, AsyncAPI, GraphQL, or other contract.
  evidence:
  - status: 200
    url: https://epallet.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: ePallet is an online wholesale marketplace that enables bulk purchasing of a wide variety of products. The platform offers a curated selection of brands and categories, providing real‑time pricing, secure checkout, and hassle‑free delivery coordination. Shoppers can explore brands, business categories, and mixed pallets, while the site emphasizes safe and secure checkout, customer service, and guarantees. ePallet’s mission is to make bulk buying easy and efficient for both consumers and businesses.
image: https://22338452.fs1.hubspotusercontent-na1.net/hubfs/22338452/logos_storefront/main_logo_5.png
layout: provider
modified: '2026-10-29'
name: ePallet
nav: Providers
network: true
overview: 'ePallet is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include E-Commerce, Wholesale, Marketplace, Bulk Buying, and Logistics.


  ePallet''s developer surface includes support, engineering blog, pricing, signup flow, and 8 more developer resources.'
plans:
- name: ePallet Plans Pricing
  plan_count: 0
  slug: epallet-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: ePallet Rate Limits
  slug: epallet-rate-limits
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 7.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.76
  coverage:
    artifact_dirs: 21
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 2.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.8
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/epallet/epallet-2026-11-03T131557.png
security:
- kind: authentication
  name: ePallet Authentication
  slug: epallet-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: ePallet Domain Security
  slug: epallet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: epallet
tags:
- E-Commerce
- Wholesale
- Marketplace
- Bulk Buying
- Logistics
- B2B
- Retail
website: https://epallet.com/
---
