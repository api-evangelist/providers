---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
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
- description: REST API for managing social media clients, scheduling posts, monitoring mentions, and accessing analytics and reports across multiple social networks. The API is live at https://api.sendible.com/api/
  name: Sendible API
  slug: sendible-api
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/sendible/security/sendible-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sendible-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sendible.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/Sendible
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sendible/
- group: company
  title: ''
  type: Blog
  url: https://www.sendible.com/insights
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sendible.com/pricing
- group: other
  title: ''
  type: X
  url: https://x.com/sendible
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/sendible/refs/heads/main/plans/sendible-plans-pricing.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/sendible/refs/heads/main/rate-limits/sendible-rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/sendible/refs/heads/main/finops/sendible-finops.yml
- group: operate
  title: ''
  type: Support
  url: https://support.sendible.com/hc/en-us
- group: start
  title: ''
  type: SignUp
  url: https://app.sendible.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sendible.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sendible.com/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.sendible.com/changelog
- group: operate
  href: https://artifacts.apis.io/sendible/changelog/sendible-changelog.yml
  title: Sendible changelog (captured)
  type: ChangeLog
  url: changelog/sendible-changelog.yml
- group: design
  href: https://artifacts.apis.io/sendible/lifecycle/sendible-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sendible-lifecycle.yml
- group: auth
  title: ''
  type: Security
  url: https://www.sendible.com/vulnerability-reporting
- group: auth
  href: https://artifacts.apis.io/sendible/security/sendible-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sendible-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/sendible/llms/sendible-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sendible-llms.txt
- group: commercial
  href: https://artifacts.apis.io/sendible/terms/sendible-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sendible-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sendible/privacy/sendible-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sendible-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sendible/eligibility/sendible-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sendible-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sendible/ai-preferences/sendible-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sendible-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sendible/data-license/sendible-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sendible-data-license.yml
created: '2026-06-13'
description: Sendible is a social media management platform for agencies, franchises, multi-location brands and marketing teams, headquartered in London. It schedules and publishes content across Instagram, Facebook, LinkedIn, X, TikTok, Threads, Bluesky, YouTube, Google Business Profile and WordPress, centralises replies in a Priority Inbox, and produces client-facing analytics reports. Sendible operates a live REST API at api.sendible.com/api/v1 and markets an API-led path for software integrators, but the public developer portal has been retired and no machine-readable contract is published.
finops:
- has_sources: true
  method: derived
  name: Sendible Finops
  primary_unit: ''
  service_category: ''
  slug: sendible-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sendible.png
layout: provider
modified: '2026-08-13'
name: Sendible
nav: Providers
network: true
overview: 'Sendible is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Social Media, Social Media Management, Agencies, Scheduling, and Analytics.


  Sendible''s developer surface includes engineering blog, pricing, support, signup flow, changelog, and 20 more developer resources.'
plans:
- name: Sendible Plans Pricing
  plan_count: 5
  slug: sendible-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 6
  name: Sendible Rate Limits
  slug: sendible-rate-limits
score:
  band: thin
  composite: 29.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 15.1
      score: 23.0
      weight: 0.15
    base: 28.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.82
  coverage:
    artifact_dirs: 22
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 66.1
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 29.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sendible/sendible-2026-06-20T193657.png
security:
- kind: authentication
  name: Sendible Authentication
  slug: sendible-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Sendible Domain Security
  slug: sendible-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Sendible Vulnerability Disclosure
  slug: sendible-vulnerability-disclosure
  summary_line: contact published
slug: sendible
tags:
- Social Media
- Social Media Management
- Agencies
- Scheduling
- Analytics
- Monitoring
website: https://www.sendible.com/
---
