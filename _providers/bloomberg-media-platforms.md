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
- description: Access Bloomberg's real-time financial news, market reports, and editorial content through Bloomberg's news data feeds. Available to Bloomberg Terminal subscribers and enterprise data license clients.
  name: Bloomberg News API
  slug: bloomberg-news-api
- description: Content distribution API for Bloomberg's editorial content including articles, video clips, and multimedia from Bloomberg.com, Bloomberg Businessweek, and other Bloomberg media properties.
  name: Bloomberg Media API
  slug: bloomberg-media-api
artifact_total: 17
common:
- group: auth
  title: ''
  type: Security
  url: https://www.bloomberg.com/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/bloomberg-media-platforms/well-known/bloomberg-media-platforms-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomberg-media-platforms-security.txt
- group: auth
  href: https://artifacts.apis.io/bloomberg-media-platforms/well-known/bloomberg-media-platforms-bloomberg-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomberg-media-platforms-bloomberg-security.txt
- group: agent
  href: https://artifacts.apis.io/bloomberg-media-platforms/well-known/bloomberg-media-platforms-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bloomberg-media-platforms-well-known.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-media-platforms/hosts/bloomberg-media-platforms-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bloomberg-media-platforms-hosts.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-media-platforms/vendors/bloomberg-media-platforms-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bloomberg-media-platforms-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bloomberg-media-platforms/security/bloomberg-media-platforms-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bloomberg-media-platforms-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-media-platforms/plans/bloomberg-media-platforms-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bloomberg-media-platforms-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bloomberg-media-platforms/rate-limits/bloomberg-media-platforms-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bloomberg-media-platforms-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-media-platforms/finops/bloomberg-media-platforms-finops.yml
  title: ''
  type: FinOps
  url: finops/bloomberg-media-platforms-finops.yml
- group: company
  title: ''
  type: Website
  url: https://bloomberg.com
- group: other
  title: Bloomberg
  type: ParentCompany
  url: https://apis.io/providers/bloomberg/
- group: auth
  href: https://artifacts.apis.io/bloomberg-media-platforms/security/bloomberg-media-platforms-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bloomberg-media-platforms-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BloombergMedia
- group: start
  title: ''
  type: Portal
  url: https://www.bloomberg.com/professional/
- group: docs
  title: ''
  type: Documentation
  url: https://www.bloomberg.com/professional/solution/news/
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
  href: https://artifacts.apis.io/bloomberg-media-platforms/terms/bloomberg-media-platforms-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bloomberg-media-platforms-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-media-platforms/eligibility/bloomberg-media-platforms-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bloomberg-media-platforms-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bloomberg-media-platforms/ai-preferences/bloomberg-media-platforms-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bloomberg-media-platforms-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-media-platforms/data-license/bloomberg-media-platforms-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bloomberg-media-platforms-data-license.yml
created: '2024-01-01'
description: Bloomberg Media Platforms encompass Bloomberg's digital news and content distribution channels including Bloomberg.com, Bloomberg Businessweek, Bloomberg Markets, Bloomberg Technology, Bloomberg Opinion, and Bloomberg Quicktake. Bloomberg provides news APIs for distributing financial news, market data updates, and editorial content to institutional clients and media partners.
features:
- description: Real-time financial news and market updates from Bloomberg's newsroom.
  name: Real-Time News
- description: Search and filter Bloomberg news archives by company, topic, and date.
  name: News Search
- description: Original reporting and investigative journalism from Bloomberg journalists.
  name: Exclusive Reporting
- description: Columnist opinions and editorial analysis on financial and economic topics.
  name: Bloomberg Opinion
- description: Digital video and multimedia content for financial news consumption.
  name: Bloomberg Quicktake
- description: In-depth analysis of global financial markets and investment trends.
  name: Bloomberg Markets Magazine
finops:
- has_sources: false
  method: generated
  name: Bloomberg Media Platforms Finops
  primary_unit: request
  service_category: API
  slug: bloomberg-media-platforms-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bloomberg-media-platforms.png
layout: provider
modified: '2026-09-16'
name: Bloomberg Media Platforms
nav: Providers
network: true
overview: 'Bloomberg Media Platforms is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Media, News, Financial News, Digital Media, and Bloomberg.com.


  Bloomberg Media Platforms'' developer surface includes developer portal, documentation, support, and 20 more developer resources.'
plans:
- name: Bloomberg Media Platforms Plans Pricing
  plan_count: 3
  slug: bloomberg-media-platforms-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 5
  name: Bloomberg Media Platforms Rate Limits
  slug: bloomberg-media-platforms-rate-limits
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    base: 21.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.88
  coverage:
    artifact_dirs: 17
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 67.9
    operational_transparency: 21.4
  previous_composite: 22.9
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
screenshot: https://apis.io/screenshots/bloomberg-media-platforms/bloomberg-media-platforms-2026-07-25T203403.png
security:
- kind: domain-security
  name: Bloomberg Media Platforms Domain Security
  slug: bloomberg-media-platforms-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Bloomberg Media Platforms Vulnerability Disclosure
  slug: bloomberg-media-platforms-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: bloomberg-media-platforms
tags:
- Media
- News
- Financial News
- Digital Media
- Bloomberg.com
- Bloomberg Businessweek
- Bloomberg
use_cases:
- description: Monitor breaking financial news and market-moving events in real time.
  name: News Monitoring
- description: Apply NLP to Bloomberg news for financial sentiment analysis.
  name: Sentiment Analysis
- description: Integrate Bloomberg news into research and analytics platforms.
  name: Research Integration
- description: License Bloomberg content for distribution on third-party platforms.
  name: Content Licensing
website: https://bloomberg.com
---
