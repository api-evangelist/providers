---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 4.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The MediaRadar Client API delivers MediaRadar brand, contacts and advertising data to existing clients over REST. It is fronted by Azure API Management and documented through the MediaRadar Client API
  name: MediaRadar Client API
  slug: mediaradar-client-api
artifact_total: 6
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.mediaradar.com/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.mediaradar.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api-portal.mediaradar.com/
- group: start
  title: ''
  type: SignUp
  url: https://api-portal.mediaradar.com/signin
- group: company
  title: ''
  type: Blog
  url: https://www.mediaradar.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mediaradar.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mediaradar.com/privacy
- group: auth
  href: https://artifacts.apis.io/media-radar/authentication/media-radar-authentication.yml
  title: ''
  type: Authentication
  url: authentication/media-radar-authentication.yml
- group: auth
  href: https://artifacts.apis.io/media-radar/security/media-radar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/media-radar-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/media-radar/security/media-radar-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/media-radar-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.mediaradar.com/
- group: operate
  title: ''
  type: Support
  url: https://www.mediaradar.com/customer-support
- group: design
  href: https://artifacts.apis.io/media-radar/conformance/media-radar-conformance.yml
  title: ''
  type: Conformance
  url: conformance/media-radar-conformance.yml
- group: build
  href: https://artifacts.apis.io/media-radar/packages/media-radar-packages.yml
  title: ''
  type: Packages
  url: packages/media-radar-packages.yml
- group: agent
  href: https://artifacts.apis.io/media-radar/llms/media-radar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/media-radar-llms.txt
- group: commercial
  href: https://artifacts.apis.io/media-radar/plans/media-radar-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/media-radar-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/media-radar/rate-limits/media-radar-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/media-radar-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/media-radar/terms/media-radar-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/media-radar-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/media-radar/privacy/media-radar-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/media-radar-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/media-radar/compliance/media-radar-compliance.yml
  title: ''
  type: Attestations
  url: compliance/media-radar-compliance.yml
- group: other
  href: https://artifacts.apis.io/media-radar/eligibility/media-radar-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/media-radar-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/media-radar/ai-preferences/media-radar-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/media-radar-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/media-radar/data-license/media-radar-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/media-radar-data-license.yml
coverage:
  checked: '2026-08-12'
  detail: The MediaRadar Client API Portal is an Azure API Management developer portal whose catalog is published to signed-in clients only — its own management endpoint returns an empty collection anonymously (GET /developer/apis?api-version=2022-04-01-preview -> 200 {"value":[],"nextLink":null}), so no endpoint, schema or quota is readable without a MediaRadar client account.
  evidence:
  - status: 200
    url: https://api-portal.mediaradar.com/developer/apis?api-version=2022-04-01-preview
  - status: 200
    url: https://api-portal.mediaradar.com/developer/products?api-version=2022-04-01-preview
  - status: 404
    url: https://api.mediaradar.com/openapi.json
  - status: 404
    url: https://api-portal.mediaradar.com/openapi.json
  - status: 404
    url: https://www.mediaradar.com/.well-known/agent-card.json
  reason: customer-only-docs
  state: gated
created: '2026-07-17'
description: MediaRadar (now incorporating the data and capabilities of Vivvix) is a marketing and advertising intelligence platform that tracks advertising investment, creative, and brand activity across streaming and linear TV, digital and programmatic, social, retail media, out-of-home, radio, podcast, and print. It serves brands, agencies, publishers, platforms, and consultancies with competitive, commercial, creative, market, and political ad intelligence used to inform mission-critical marketing and sales decisions. MediaRadar delivers its data through a web UX, data feeds, and a client REST API. The MediaRadar Client API Portal is a private Azure API Management developer portal gated behind client sign-in; API endpoints and schemas are not published publicly, and integrations authenticate with a per-client API Key. This profile was surfaced as a portfolio company of Bain Capital Ventures and enriched by the API Evangelist pipeline.
image: https://www.mediaradar.com/hubfs/Website%20Featured%20Image.png
layout: provider
modified: '2026-10-06'
name: Media Radar
nav: Providers
network: true
overview: 'Media Radar is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Commerce, Advertising Intelligence, Marketing Intelligence, and Competitive Intelligence.


  Media Radar''s developer surface includes signup flow, engineering blog, authentication, support, and 19 more developer resources.'
plans:
- name: Media Radar Plans Pricing
  plan_count: 0
  slug: media-radar-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: Media Radar Rate Limits
  slug: media-radar-rate-limits
score:
  band: emerging
  composite: 26.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 25.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.26
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 26.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/media-radar/media-radar-2026-08-07T172326.png
security:
- kind: authentication
  name: Media Radar Authentication
  slug: media-radar-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Media Radar Domain Security
  slug: media-radar-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Media Radar Trust Center
  slug: media-radar-trust-center
  summary_line: SOC 2 Type I
slug: media-radar
tags:
- Company
- Commerce
- Advertising Intelligence
- Marketing Intelligence
- Competitive Intelligence
- Advertising
- Media
- Data
website: https://www.mediaradar.com/
---
