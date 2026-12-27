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
api_count: 0
artifact_total: 15
common:
- group: auth
  title: ''
  type: Security
  url: https://www.bloomberg.com/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/bloomberg-tv/well-known/bloomberg-tv-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomberg-tv-security.txt
- group: auth
  href: https://artifacts.apis.io/bloomberg-tv/well-known/bloomberg-tv-bloomberg-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomberg-tv-bloomberg-security.txt
- group: agent
  href: https://artifacts.apis.io/bloomberg-tv/well-known/bloomberg-tv-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bloomberg-tv-well-known.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-tv/hosts/bloomberg-tv-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bloomberg-tv-hosts.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-tv/vendors/bloomberg-tv-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bloomberg-tv-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bloomberg-tv/security/bloomberg-tv-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bloomberg-tv-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-tv/plans/bloomberg-tv-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bloomberg-tv-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bloomberg-tv/rate-limits/bloomberg-tv-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bloomberg-tv-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-tv/finops/bloomberg-tv-finops.yml
  title: ''
  type: FinOps
  url: finops/bloomberg-tv-finops.yml
- group: company
  title: ''
  type: Website
  url: https://bloomberg.com
- group: other
  title: Bloomberg
  type: ParentCompany
  url: https://apis.io/providers/bloomberg/
- group: auth
  href: https://artifacts.apis.io/bloomberg-tv/security/bloomberg-tv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bloomberg-tv-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bloombergtelevision
- group: start
  title: ''
  type: Portal
  url: https://www.bloomberg.com/professional/
- group: docs
  title: ''
  type: Documentation
  url: https://www.bloomberg.com/live/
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
  href: https://artifacts.apis.io/bloomberg-tv/terms/bloomberg-tv-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bloomberg-tv-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-tv/eligibility/bloomberg-tv-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bloomberg-tv-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bloomberg-tv/ai-preferences/bloomberg-tv-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bloomberg-tv-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-tv/data-license/bloomberg-tv-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bloomberg-tv-data-license.yml
created: '2024-01-01'
description: Bloomberg TV is a 24-hour global business and financial news television network delivering real-time market coverage, business news, executive interviews, and economic analysis. Bloomberg TV reaches a global audience through cable, satellite, digital streaming, and over-the-top (OTT) platforms. The network provides live market open and close coverage, special event programming, and on-demand content access.
features:
- description: Round-the-clock live financial news and market coverage.
  name: 24/7 Live Coverage
- description: Special programming covering US and international market open and close events.
  name: Market Open and Close
- description: In-depth interviews with C-suite executives, policymakers, and economists.
  name: Executive Interviews
- description: Access Bloomberg TV segments and interviews on demand.
  name: On-Demand Video
- description: Bloomberg TV channels covering Asia, Europe, Middle East, and Americas.
  name: Multi-Region Coverage
- description: OTT and digital streaming via Bloomberg.com, app, and partner platforms.
  name: Digital Streaming
finops:
- has_sources: false
  method: generated
  name: Bloomberg TV Finops
  primary_unit: request
  service_category: API
  slug: bloomberg-tv-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bloomberg-tv.png
layout: provider
modified: '2026-09-16'
name: Bloomberg TV
nav: Providers
network: true
overview: 'Bloomberg TV is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Bloomberg TV, Television, Financial News, Media, and Streaming.


  Bloomberg TV''s developer surface includes developer portal, documentation, support, and 20 more developer resources.'
plans:
- name: Bloomberg TV Plans Pricing
  plan_count: 3
  slug: bloomberg-tv-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 5
  name: Bloomberg TV Rate Limits
  slug: bloomberg-tv-rate-limits
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    base: 19.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.37
  coverage:
    artifact_dirs: 17
    catalog_earned: 33.0
    catalog_earned_first_party: 0.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 58.9
    operational_transparency: 16.7
  previous_composite: 21.4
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
screenshot: https://apis.io/screenshots/bloomberg-tv/bloomberg-tv-2026-07-25T203405.png
security:
- kind: domain-security
  name: Bloomberg TV Domain Security
  slug: bloomberg-tv-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Bloomberg TV Vulnerability Disclosure
  slug: bloomberg-tv-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: bloomberg-tv
tags:
- Bloomberg TV
- Television
- Financial News
- Media
- Streaming
- Live Coverage
- Bloomberg
use_cases:
- description: Display Bloomberg TV live on trading floor screens for market monitoring.
  name: Trading Floor Displays
- description: Embed Bloomberg TV content on licensed financial news websites.
  name: Digital Publishing
- description: Deploy Bloomberg TV to corporate offices and financial institutions.
  name: Enterprise Deployment
- description: Monitor Bloomberg TV coverage for media analysis and research.
  name: Research and Media Monitoring
website: https://bloomberg.com
---
