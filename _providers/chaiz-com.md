---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.chaiz.com
  baseurl_source: declared
  description: Partner API for searching, comparing and selling vehicle service contracts.
  name: Chaiz Partner API
  slug: chaiz-partner-api
artifact_total: 5
common:
- group: operate
  href: https://artifacts.apis.io/chaiz-com/rate-limits/chaiz-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chaiz-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/chaiz-com/plans/chaiz-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chaiz-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/chaiz-com/authentication/chaiz-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chaiz-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/chaiz-com/errors/chaiz-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/chaiz-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/chaiz-com/conformance/chaiz-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chaiz-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/chaiz-com/llms/chaiz-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chaiz-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/chaiz-com/well-known/chaiz-com-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/chaiz-com-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/chaiz-com/well-known/chaiz-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chaiz-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/chaiz-com/hosts/chaiz-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chaiz-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/chaiz-com/vendors/chaiz-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chaiz-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.chaiz.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.chaiz.com/legal/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.chaiz.com/category/news
- group: auth
  href: https://artifacts.apis.io/chaiz-com/security/chaiz-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chaiz-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chaiz.com/
- group: docs
  title: ''
  type: Documentation
  url: https://dev-docs.chaiz.com/
- group: docs
  title: ''
  type: APIReference
  url: https://dev-docs.chaiz.com/reference/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://dev-docs.chaiz.com/getting-started/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.chaiz.com/blog
- group: commercial
  href: https://artifacts.apis.io/chaiz-com/terms/chaiz-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chaiz-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chaiz-com/privacy/chaiz-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chaiz-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chaiz-com/eligibility/chaiz-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chaiz-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/chaiz-com/ai-preferences/chaiz-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/chaiz-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/chaiz-com/data-license/chaiz-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/chaiz-com-data-license.yml
created: '2026-11-03'
description: Chaiz is an online marketplace that connects consumers with vehicle service contract providers, offering transparent, digital‑first extended warranty options. The platform enables users to compare plans, get instant quotes, and purchase coverage online without sales pressure. Chaiz emphasizes fair pricing, a wide selection of vetted providers, and a fully remote team spread across North America, Africa, and Europe. It serves both end‑customers and partners through a documented Partner API for integration.
image: https://cdn.prod.website-files.com/62f3a95300236f13d26a4e0e/64775dd984d340b032749fbd_opengraph-1.png
layout: provider
modified: '2026-11-03'
name: Chaiz
nav: Providers
network: true
overview: 'Chaiz is listed with 1 API on the [APIs.io](https://apis.io/) network: Partner API. Tagged areas include Marketplace, Automotive, Extended Warranty, and Digital-First.


  Chaiz''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, and 19 more developer resources.'
plans:
- name: Chaiz Plans Pricing
  plan_count: 4
  slug: chaiz-com-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 6
  name: Chaiz Rate Limits
  slug: chaiz-com-rate-limits
score:
  band: developing
  composite: 45.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 44.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.89
  coverage:
    artifact_dirs: 23
    catalog_earned: 56.0
    catalog_earned_first_party: 24.0
    catalog_gap: 59.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 4.5
    contract_quality: 44.6
    developer_ergonomics: 41.9
    discoverability: 76.8
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/chaiz-com/chaiz-com-2026-12-08T195805.png
security:
- kind: authentication
  name: Chaiz Authentication
  slug: chaiz-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Chaiz Domain Security
  slug: chaiz-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: chaiz-com
tags:
- Marketplace
- Automotive
- Extended Warranty
- Digital-First
website: https://chaiz.com/
---
