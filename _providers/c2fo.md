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
- group: company
  title: ''
  type: Blog
  url: https://c2fo.com/newsroom/
- group: company
  title: ''
  type: BlogRSS
  url: https://c2fo.com/newsroom/feed/
- group: auth
  href: https://artifacts.apis.io/c2fo/security/c2fo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/c2fo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://c2fo.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/c2fo
- group: company
  title: ''
  type: Blog
  url: https://c2fo.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://c2fo.com/contact-us/
- group: start
  title: ''
  type: Login
  url: https://c2fo.com/login/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://c2fo.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://c2fo.com/terms-of-use/
- group: commercial
  href: https://artifacts.apis.io/c2fo/terms/c2fo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/c2fo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/c2fo/privacy/c2fo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/c2fo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/c2fo/eligibility/c2fo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/c2fo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/c2fo/ai-preferences/c2fo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/c2fo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/c2fo/data-license/c2fo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/c2fo-data-license.yml
created: '2026-07-17'
description: C2FO is a fintech company operating the world's largest on-demand working capital platform, connecting enterprise buyers with their suppliers to enable early invoice payment. Through dynamic discounting, supply chain finance, and marketplace-based funding, suppliers name the discount rate at which they are willing to be paid early while buyers put idle cash to work or free up liquidity. Backed by SoftBank Vision Fund and Union Square Ventures, C2FO serves a global network of businesses across supply chains. No public developer API or developer portal is currently published; this profile captures the company's public web, security, and legal surface.
image: https://c2fo.com/wp-content/uploads/2023/04/Screenshot-2023-03-23-at-9.44.34-AM.png
layout: provider
modified: '2026-10-06'
name: C2FO
nav: Providers
network: true
overview: 'C2FO is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Working Capital, Supply Chain Finance, and Dynamic Discounting.


  C2FO''s developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.31
      facet: regulatory
      mean: 19.5
      score: 4.1
      weight: 0.15
    base: 10.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.23
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 8.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/c2fo/c2fo-2026-07-25T204154.png
security:
- kind: domain-security
  name: C2FO Domain Security
  slug: c2fo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: c2fo
tags:
- Company
- Fintech
- Working Capital
- Supply Chain Finance
- Dynamic Discounting
- Invoice Financing
- Cash Flow
- Payments
website: https://c2fo.com
---
