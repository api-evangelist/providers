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
  href: https://artifacts.apis.io/artlimesd1e6/hosts/artlimesd1e6-hosts.yml
  title: ''
  type: Hosts
  url: hosts/artlimesd1e6-hosts.yml
- group: other
  href: https://artifacts.apis.io/artlimesd1e6/vendors/artlimesd1e6-vendors.yml
  title: ''
  type: Vendors
  url: vendors/artlimesd1e6-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://artlimes.com/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/artlimes
- group: auth
  href: https://artifacts.apis.io/artlimesd1e6/security/artlimesd1e6-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/artlimesd1e6-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://artlimes.com
- group: docs
  title: ''
  type: Documentation
  url: https://artlimes.com/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://artlimes.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://artlimes.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://artlimes.com/help
- group: company
  title: ''
  type: Blog
  url: https://blog.musicartmagazine.com/artlimes-launches-innovative-global-marketplace-art-online/
- group: commercial
  href: https://artifacts.apis.io/artlimesd1e6/terms/artlimesd1e6-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/artlimesd1e6-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/artlimesd1e6/privacy/artlimesd1e6-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/artlimesd1e6-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/artlimesd1e6/eligibility/artlimesd1e6-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/artlimesd1e6-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/artlimesd1e6/data-license/artlimesd1e6-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/artlimesd1e6-data-license.yml
coverage:
  checked: 2026-09-26
  detail: Documentation pages require JavaScript and provide no machine‑readable spec.
  evidence:
  - status: 200
    url: https://artlimes.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-26'
description: Artlimesd1e6 operates Artlimes, a global online marketplace connecting artists, galleries, and collectors to buy and sell original art, prints, design, jewellery, and NFTs. The platform offers a curated catalog across 75 countries, supports multiple payment methods, and provides tools for creators to showcase and monetize their work, aiming to democratize access to art and design worldwide.
layout: provider
modified: '2026-09-26'
name: Artlimesd1e6
nav: Providers
network: true
overview: 'Artlimesd1e6 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Art, Design, and NFT.


  Artlimesd1e6''s developer surface includes documentation, support, engineering blog, and 12 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 15.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.21
  coverage:
    artifact_dirs: 14
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 53.6
    operational_transparency: 4.8
  previous_composite: 14.2
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/artlimesd1e6/artlimesd1e6-2026-10-11T100439.png
security:
- kind: domain-security
  name: Artlimesd1e6 Domain Security
  slug: artlimesd1e6-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: artlimesd1e6
tags:
- Company
- Marketplace
- Art
- Design
- NFT
- E-Commerce
website: https://artlimes.com
---
