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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Access Bloomberg TV and Radio content including video clips, interview segments, market coverage segments, and audio content for licensed distribution to enterprise clients and media partners.
  name: Bloomberg Media Content API
  slug: bloomberg-media-content-api
- description: Embed or access Bloomberg TV live stream for licensed digital distribution on websites, apps, and digital platforms. Includes live market coverage, news programming, and special event coverage.
  name: Bloomberg Live Streaming API
  slug: bloomberg-live-stream
artifact_total: 17
common:
- group: auth
  title: ''
  type: Security
  url: https://www.bloomberg.com/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/bloomberg-television-and-radio/well-known/bloomberg-television-and-radio-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomberg-television-and-radio-security.txt
- group: auth
  href: https://artifacts.apis.io/bloomberg-television-and-radio/well-known/bloomberg-television-and-radio-bloomberg-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomberg-television-and-radio-bloomberg-security.txt
- group: agent
  href: https://artifacts.apis.io/bloomberg-television-and-radio/well-known/bloomberg-television-and-radio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bloomberg-television-and-radio-well-known.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-television-and-radio/hosts/bloomberg-television-and-radio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bloomberg-television-and-radio-hosts.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-television-and-radio/vendors/bloomberg-television-and-radio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bloomberg-television-and-radio-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bloomberg-television-and-radio/security/bloomberg-television-and-radio-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bloomberg-television-and-radio-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-television-and-radio/plans/bloomberg-television-and-radio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bloomberg-television-and-radio-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bloomberg-television-and-radio/rate-limits/bloomberg-television-and-radio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bloomberg-television-and-radio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-television-and-radio/finops/bloomberg-television-and-radio-finops.yml
  title: ''
  type: FinOps
  url: finops/bloomberg-television-and-radio-finops.yml
- group: company
  title: ''
  type: Website
  url: https://bloomberg.com
- group: other
  title: Bloomberg
  type: ParentCompany
  url: https://apis.io/providers/bloomberg/
- group: auth
  href: https://artifacts.apis.io/bloomberg-television-and-radio/security/bloomberg-television-and-radio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bloomberg-television-and-radio-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://www.bloomberg.com/professional/
- group: docs
  title: ''
  type: Documentation
  url: https://www.bloomberg.com/media-distribution/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bloomberg.com/notices/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bloomberg.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://www.bloomberg.com/professional/support/
- group: commercial
  href: https://artifacts.apis.io/bloomberg-television-and-radio/terms/bloomberg-television-and-radio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bloomberg-television-and-radio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-television-and-radio/eligibility/bloomberg-television-and-radio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bloomberg-television-and-radio-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bloomberg-television-and-radio/ai-preferences/bloomberg-television-and-radio-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bloomberg-television-and-radio-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-television-and-radio/data-license/bloomberg-television-and-radio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bloomberg-television-and-radio-data-license.yml
created: '2024-01-01'
description: Bloomberg Television is a 24-hour global business and financial news television network, while Bloomberg Radio provides all-news financial radio coverage. Bloomberg TV and Radio deliver breaking market news, interviews with business leaders, economic analysis, and market commentary. Content is distributed via cable, satellite, streaming, and digital platforms globally.
features:
- description: Round-the-clock global financial and business news coverage.
  name: 24/7 Financial News
- description: Live coverage of major market open and close events.
  name: Market Open and Close Coverage
- description: In-depth interviews with business leaders, economists, and policymakers.
  name: Executive Interviews
- description: All-news audio coverage for on-the-go financial news consumption.
  name: Bloomberg Radio
- description: Access archived Bloomberg TV segments and interviews on demand.
  name: On-Demand Content
- description: Regional Bloomberg TV channels covering Asia, Europe, and US markets.
  name: International Coverage
finops:
- has_sources: false
  method: generated
  name: Bloomberg Television and Radio Finops
  primary_unit: request
  service_category: API
  slug: bloomberg-television-and-radio-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bloomberg-television-and-radio.png
layout: provider
modified: '2026-09-16'
name: Bloomberg Television and Radio
nav: Providers
network: true
overview: 'Bloomberg Television and Radio is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Television, Radio, Financial News, Media, and Streaming.


  Bloomberg Television and Radio''s developer surface includes developer portal, documentation, support, and 19 more developer resources.'
plans:
- name: Bloomberg Television and Radio Plans Pricing
  plan_count: 3
  slug: bloomberg-television-and-radio-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 5
  name: Bloomberg Television and Radio Rate Limits
  slug: bloomberg-television-and-radio-rate-limits
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    base: 21.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.16
  coverage:
    artifact_dirs: 17
    catalog_earned: 43.0
    catalog_earned_first_party: 0.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 76.8
    operational_transparency: 16.7
  previous_composite: 23.2
  provenance: null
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
screenshot: https://apis.io/screenshots/bloomberg-television-and-radio/bloomberg-television-and-radio-2026-07-25T203405.png
security:
- kind: domain-security
  name: Bloomberg Television and Radio Domain Security
  slug: bloomberg-television-and-radio-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Bloomberg Television and Radio Vulnerability Disclosure
  slug: bloomberg-television-and-radio-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: bloomberg-television-and-radio
tags:
- Television
- Radio
- Financial News
- Media
- Streaming
- Bloomberg TV
- Bloomberg Radio
use_cases:
- description: Monitor financial markets and breaking news through live TV coverage.
  name: Market Monitoring
- description: Distribute Bloomberg TV to trading floors and enterprise environments.
  name: Enterprise TV Integration
- description: License Bloomberg TV content for redistribution on third-party platforms.
  name: Content Licensing
- description: Access Bloomberg TV content archives for media and financial research.
  name: Media Research
website: https://bloomberg.com
---
