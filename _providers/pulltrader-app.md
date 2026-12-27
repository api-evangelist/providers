---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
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
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 10.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Pulltrader platform as documented in the MCP documentation.
  name: Pulltrader API
  slug: pulltrader-api
artifact_total: 3
common:
- group: docs
  title: ''
  type: Documentation
  url: https://www.pulltrader.app/mcp/docs
- group: commercial
  href: https://artifacts.apis.io/pulltrader-app/plans/pulltrader-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pulltrader-app-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/pulltrader-app/a2a/pulltrader-app-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/pulltrader-app-a2a.yml
- group: agent
  href: https://artifacts.apis.io/pulltrader-app/well-known/pulltrader-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pulltrader-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/pulltrader-app/hosts/pulltrader-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pulltrader-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/pulltrader-app/vendors/pulltrader-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pulltrader-app-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.pulltrader.app/mcp/docs/quick-start
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Pulltrader
- group: auth
  href: https://artifacts.apis.io/pulltrader-app/security/pulltrader-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pulltrader-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pulltrader.app/
- group: commercial
  title: ''
  type: Pricing
  url: https://pulltrader.app/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pulltrader.app/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pulltrader.app/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://pulltrader.app/contact/
- group: company
  title: ''
  type: Blog
  url: https://pulltrader.app/journal/
coverage:
  checked: '2026-11-22'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://www.pulltrader.app/mcp/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-22'
description: Pulltrader provides a platform for buying, selling, and consigning trading cards and collectibles. It offers tools like Pulltrader AI, inventory management, card scanning, and a marketplace to help collectors and sellers operate more efficiently. The company aims to make the hobby easier, fairer, and more transparent, offering modern SaaS solutions without enterprise complexity.
image: https://www.pulltrader.app/images/og-image.png
layout: provider
modified: '2026-11-22'
name: Pulltrader
nav: Providers
network: true
overview: 'Pulltrader is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Trading Cards, Marketplace, Software-as-a-Service, and Collectibles.


  Pulltrader''s developer surface includes documentation, getting-started guide, pricing, support, engineering blog, and 10 more developer resources.'
plans:
- name: Pulltrader Plans Pricing
  plan_count: 3
  slug: pulltrader-app-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 22.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 23.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.55
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 67.9
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pulltrader Domain Security
  slug: pulltrader-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: pulltrader-app
tags:
- Company
- Trading Cards
- Marketplace
- Software-as-a-Service
- Collectibles
website: https://pulltrader.app/
---
