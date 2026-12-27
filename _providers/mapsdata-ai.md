---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Google Maps Scraper API providing lead generation endpoints.
  name: MapsData API
  slug: mapsdata-api
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/mapsdata-ai/rate-limits/mapsdata-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mapsdata-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mapsdata-ai/plans/mapsdata-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mapsdata-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mapsdata-ai/changelog/mapsdata-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mapsdata-ai-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://mapsdata.ai/contact
- group: auth
  href: https://artifacts.apis.io/mapsdata-ai/authentication/mapsdata-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mapsdata-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mapsdata-ai/well-known/mapsdata-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mapsdata-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/mapsdata-ai/well-known/mapsdata-ai-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mapsdata-ai-app-security.txt
- group: agent
  href: https://artifacts.apis.io/mapsdata-ai/well-known/mapsdata-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mapsdata-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/mapsdata-ai/hosts/mapsdata-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mapsdata-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/mapsdata-ai/vendors/mapsdata-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mapsdata-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mapsdata.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mapsdata.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://mapsdata.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://app.mapsdata.ai/login
- group: docs
  title: ''
  type: Documentation
  url: https://mapsdata.ai/guides
- group: operate
  title: ''
  type: ChangeLog
  url: https://mapsdata.ai/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://mapsdata.ai/api-mcp
- group: auth
  href: https://artifacts.apis.io/mapsdata-ai/security/mapsdata-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mapsdata-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mapsdata-ai/security/mapsdata-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mapsdata-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mapsdata.ai/
coverage:
  checked: '2026-11-17'
  detail: API documentation is provided as HTML pages without a downloadable OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://mapsdata.ai/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: MapsData provides a Google Maps based lead generation service, delivering verified business email addresses, phone numbers, websites, and ratings across the US, Canada, the UK, and Australia. Users can select business types and locations to receive curated lists for outreach, with a free trial offering 500 verification credits and paid plans starting at $15/month. The platform emphasizes data accuracy, compliance with Google’s terms, and offers API access for automated integration.
image: https://mapsdata.ai/static/og-mapsdata-2026.png
layout: provider
modified: '2026-11-17'
name: MapsData
nav: Providers
network: true
overview: 'MapsData is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Lead Generation, Google Maps, Email Scraping, and B2B.


  MapsData''s developer surface includes changelog, authentication, pricing, documentation, getting-started guide, and 15 more developer resources.'
plans:
- name: MapsData Plans Pricing
  plan_count: 4
  slug: mapsdata-ai-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 4
  name: MapsData Rate Limits
  slug: mapsdata-ai-rate-limits
score:
  band: thin
  composite: 35.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    base: 33.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.2
  coverage:
    artifact_dirs: 12
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 76.8
    operational_transparency: 52.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mapsdata-ai/mapsdata-ai-2026-12-08T230050.png
security:
- kind: authentication
  name: MapsData Authentication
  slug: mapsdata-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: MapsData Domain Security
  slug: mapsdata-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: MapsData Vulnerability Disclosure
  slug: mapsdata-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: mapsdata-ai
tags:
- Company
- Lead Generation
- Google Maps
- Email Scraping
- B2B
website: https://mapsdata.ai/
---
