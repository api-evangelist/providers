---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    rate_limit_signal: false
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
- description: Auth-gated partner/agent API portal for HotelTonight hotel supply and booking operations. Requires partner-agent credentials; no public OpenAPI is published.
  name: HotelTonight Partner API
  slug: hoteltonight-partner-api
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://www.hoteltonight.com
- group: operate
  title: ''
  type: Support
  url: https://www.hoteltonight.com/customer-support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hoteltonight.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hoteltonight.com/terms-of-use/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hoteltonight
- group: auth
  title: ''
  type: Security
  url: https://www.hoteltonight.com/terms-of-use/security
- group: auth
  title: ''
  type: Compliance
  url: https://www.hoteltonight.com/terms-of-use/security
- group: auth
  href: https://artifacts.apis.io/hotel-tonight/security/hotel-tonight-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hotel-tonight-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hotel-tonight/security/hotel-tonight-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hotel-tonight-domain-security.yml
- group: design
  href: https://artifacts.apis.io/hotel-tonight/conformance/hotel-tonight-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hotel-tonight-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hotel-tonight/llms/hotel-tonight-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hotel-tonight-llms.txt
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api-docs.hoteltonight.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.hoteltonight.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.hoteltonight.com/hotel-partners
- group: auth
  href: https://artifacts.apis.io/hotel-tonight/authentication/hotel-tonight-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hotel-tonight-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/hotel-tonight/terms/hotel-tonight-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hotel-tonight-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hotel-tonight/privacy/hotel-tonight-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hotel-tonight-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hotel-tonight/compliance/hotel-tonight-compliance.yml
  title: ''
  type: Attestations
  url: compliance/hotel-tonight-compliance.yml
- group: other
  href: https://artifacts.apis.io/hotel-tonight/eligibility/hotel-tonight-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hotel-tonight-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hotel-tonight/ai-preferences/hotel-tonight-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hotel-tonight-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hotel-tonight/data-license/hotel-tonight-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hotel-tonight-data-license.yml
created: '2026-07-17'
description: HotelTonight is a last-minute hotel booking service founded in 2010 in San Francisco and acquired by Airbnb in 2019 for a reported $400 million. Through its mobile app and website it offers curated same-day and near-term deals on boutique, independent, and chain hotels across thousands of cities worldwide, with more than 15 million app downloads. Its developer surface is a partner/agent-facing portal (api-docs.hoteltonight.com) rather than a publicly documented API; this profile is maintained in the API Evangelist network as an enrichment lead.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hotel-tonight.png
layout: provider
modified: '2026-08-08'
name: Hotel Tonight
nav: Providers
network: true
overview: 'Hotel Tonight is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Travel, Hotels, and Booking.


  Hotel Tonight''s developer surface includes support, documentation, signup flow, authentication, and 17 more developer resources.'
random_paper: 30
score:
  band: thin
  composite: 33.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    base: 30.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.62
  coverage:
    artifact_dirs: 14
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
    developer_ergonomics: 41.9
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 33.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hotel-tonight/hotel-tonight-2026-07-25T221516.png
security:
- kind: authentication
  name: Hotel Tonight Authentication
  slug: hotel-tonight-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Hotel Tonight Domain Security
  slug: hotel-tonight-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Hotel Tonight Vulnerability Disclosure
  slug: hotel-tonight-vulnerability-disclosure
  summary_line: no policy recorded
slug: hotel-tonight
tags:
- Company
- Consumer
- Travel
- Hotels
- Booking
- Hospitality
- Mobile
- Airbnb
website: https://www.hoteltonight.com
---
