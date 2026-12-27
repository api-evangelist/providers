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
- description: Koyfin provides financial data and analytics via its web platform; no public machine‑readable API contract was found.
  name: Koyfin API
  slug: koyfin-api
artifact_total: 4
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.koyfin.com/terms-and-conditions
- group: commercial
  href: https://artifacts.apis.io/koyfin/plans/koyfin-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/koyfin-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://www.koyfin.com/vulnerability-disclosure-policy
- group: auth
  href: https://artifacts.apis.io/koyfin/well-known/koyfin-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/koyfin-security.txt
- group: agent
  href: https://artifacts.apis.io/koyfin/well-known/koyfin-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/koyfin-well-known.yml
- group: other
  href: https://artifacts.apis.io/koyfin/hosts/koyfin-hosts.yml
  title: ''
  type: Hosts
  url: hosts/koyfin-hosts.yml
- group: other
  href: https://artifacts.apis.io/koyfin/vendors/koyfin-vendors.yml
  title: ''
  type: Vendors
  url: vendors/koyfin-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.koyfin.com/
- group: operate
  title: ''
  type: Support
  url: https://www.koyfin.com/help/
- group: start
  title: ''
  type: SignUp
  url: https://app.koyfin.com/register
- group: commercial
  title: ''
  type: Pricing
  url: https://www.koyfin.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.koyfin.com/data-coverage/news/
- group: company
  title: ''
  type: Blog
  url: https://www.koyfin.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.koyfin.com/help/topic/getting-started/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Koyfin
- group: auth
  href: https://artifacts.apis.io/koyfin/security/koyfin-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/koyfin-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/koyfin/security/koyfin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/koyfin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.koyfin.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.koyfin.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.koyfin.com/privacy-policy
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 403
    url: https://app.koyfin.com/mcp
  - status: 403
    url: https://trust.koyfin.com/mcp
  - status: 200
    url: https://www.koyfin.com
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: Koyfin provides a modern investment platform delivering comprehensive financial data, analytics, and research tools for advisors, investors, and asset managers. The service offers market coverage, customizable dashboards, portfolio analysis, and client-ready reporting, aiming to streamline investment decision‑making and improve efficiency across the financial industry.
image: https://www.koyfin.com/wp-content/uploads/2022/10/Screenshot-2022-10-04-at-19.21.14.png
layout: provider
modified: '2026-12-05'
name: Koyfin
nav: Providers
network: true
overview: 'Koyfin is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Data, Analytics, Investment, and Platform.


  Koyfin''s developer surface includes support, signup flow, pricing, engineering blog, getting-started guide, documentation, and 14 more developer resources.'
plans:
- name: Koyfin Plans Pricing
  plan_count: 6
  slug: koyfin-plans-pricing
random_paper: 16
score:
  band: thin
  composite: 29.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 28.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.56
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 69.6
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/koyfin/koyfin-2026-12-08T223423.png
security:
- kind: domain-security
  name: Koyfin Domain Security
  slug: koyfin-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Koyfin Vulnerability Disclosure
  slug: koyfin-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: koyfin
tags:
- Finance
- Data
- Analytics
- Investment
- Platform
website: https://www.koyfin.com
---
