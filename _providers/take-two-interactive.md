---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - finops
  - rate-limits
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
- description: An undocumented Take-Two API host. api.take2games.com resolves to a Google Cloud load balancer that returns a bare 403 Forbidden on every path probed, including the root. The sibling T2GP platform hos
  name: Take-Two Interactive Software API
  slug: take-two-interactive-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/take-two-interactive/plans/take-two-interactive-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/take-two-interactive-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/take-two-interactive/rate-limits/take-two-interactive-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/take-two-interactive-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/take-two-interactive/finops/take-two-interactive-finops.yml
  title: ''
  type: FinOps
  url: finops/take-two-interactive-finops.yml
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.take2games.com/
- group: company
  title: ''
  type: Careers
  url: https://www.take2games.com/careers
- group: company
  title: ''
  type: Website
  url: https://www.take2games.com
- group: operate
  title: ''
  type: Support
  url: https://www.take2games.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.take2games.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.take2games.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/take-two-archive
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/take-2-interactive-software-inc-
- group: company
  title: ''
  type: Blog
  url: https://ir.take2games.com/rss/news-releases.xml
- group: auth
  href: https://artifacts.apis.io/take-two-interactive/security/take-two-interactive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/take-two-interactive-domain-security.yml
- group: design
  href: https://artifacts.apis.io/take-two-interactive/lifecycle/take-two-interactive-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/take-two-interactive-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/take-two-interactive/llms/take-two-interactive-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/take-two-interactive-llms.txt
- group: commercial
  href: https://artifacts.apis.io/take-two-interactive/terms/take-two-interactive-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/take-two-interactive-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/take-two-interactive/privacy/take-two-interactive-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/take-two-interactive-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/take-two-interactive/eligibility/take-two-interactive-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/take-two-interactive-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/take-two-interactive/ai-preferences/take-two-interactive-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/take-two-interactive-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/take-two-interactive/data-license/take-two-interactive-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/take-two-interactive-data-license.yml
coverage:
  checked: '2026-09-06'
  detail: Take-Two's developer hosts docs.take2games.com and dev.take2games.com answer every path, including every /.well-known/ path, with a 302 to a Vouch Proxy + FusionAuth SSO login at fusionauth-vouch-proxy.t2gp.take2games.com, while the host previously on record, developer.take2games.com, no longer resolves at all.
  evidence:
  - status: 302
    url: https://docs.take2games.com/.well-known/api-catalog
  - status: 302
    url: https://dev.take2games.com/
  - status: 0
    url: https://developer.take2games.com/docs
  - status: 403
    url: https://api.take2games.com/openapi.json
  - status: 200
    url: https://api.t2gp.take2games.com/health
  reason: partner-login
  state: gated
created: '2026-04-19'
description: 'Take-Two Interactive Software, Inc. (NASDAQ: TTWO) is a US interactive-entertainment holding company headquartered in New York City that develops and publishes video games through its labels Rockstar Games, 2K, Zynga and Ghost Story Games. It is a Fortune 1000 corporation. Take-Two operates real API infrastructure — api.take2games.com and the T2GP (Take-Two Game Platform) API at api.t2gp.take2games.com, the backend behind its launcher and account system — but it runs no public developer program: no developer portal, no published reference, no machine-readable contract, no SDKs, and no plans or rate limits. Its developer-surface hosts (docs.take2games.com, dev.take2games.com) redirect every request to a FusionAuth SSO login.'
finops:
- has_sources: true
  method: generated
  name: Take-Two Interactive Software Finops
  primary_unit: ''
  service_category: Interactive Entertainment
  slug: take-two-interactive-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/take-two-interactive.png
layout: provider
modified: '2026-09-06'
name: Take-Two Interactive Software
nav: Providers
network: true
overview: 'Take-Two Interactive Software is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Gaming, Video Games, Entertainment, Publishing, and Software.


  Take-Two Interactive Software''s developer surface includes support, engineering blog, and 18 more developer resources.'
plans:
- name: Take-Two Interactive Software Plans Pricing
  plan_count: 0
  slug: take-two-interactive-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: Take-Two Interactive Software Rate Limits
  slug: take-two-interactive-rate-limits
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 15.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.19
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 66.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 14.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/take-two-interactive/take-two-interactive-2026-10-11T194409.png
security:
- kind: domain-security
  name: Take-Two Interactive Software Domain Security
  slug: take-two-interactive-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: take-two-interactive
tags:
- Gaming
- Video Games
- Entertainment
- Publishing
- Software
- Fortune 1000
website: https://www.take2games.com
---
