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
artifact_total: 2
common:
- group: other
  title: Hillhouse Investment
  type: ParentCompany
  url: https://apis.io/providers/hillhouse/
- group: company
  title: ''
  type: Website
  url: https://www.versuni.com
- group: company
  title: ''
  type: About
  url: https://www.versuni.com/about-us
- group: operate
  title: ''
  type: Support
  url: https://www.versuni.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.versuni.com/newsroom
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.versuni.com/privacy-notice
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.versuni.com/terms-of-use
- group: auth
  title: ''
  type: Security
  url: https://www.versuni.com/security
- group: auth
  href: https://artifacts.apis.io/versuni/well-known/versuni-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/versuni-security.txt
- group: agent
  href: https://artifacts.apis.io/versuni/well-known/versuni-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/versuni-well-known.yml
- group: auth
  href: https://artifacts.apis.io/versuni/security/versuni-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/versuni-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/versuni/security/versuni-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/versuni-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/versuni/llms/versuni-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/versuni-llms.txt
- group: commercial
  href: https://artifacts.apis.io/versuni/terms/versuni-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/versuni-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/versuni/privacy/versuni-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/versuni-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/versuni/ai-preferences/versuni-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/versuni-ai-preferences.yml
created: '2026-07-17'
description: Versuni is a global domestic-appliances company headquartered in Amsterdam, Netherlands, formed when Philips Domestic Appliances was carved out and acquired by Hillhouse Investment in 2021. With more than 130 years of heritage, roughly 6,400 employees and a presence in over 100 countries, Versuni designs and sells cooking, coffee, garment-care, floor-care and climate-care products under brands including Philips, Saeco, Gaggia, Preethi, Senseo and L'OR Barista. Its connected appliances are supported by the consumer HomeID app (formerly NutriU). Versuni publishes no public developer API program; its public API-adjacent surface is limited to an RFC 9116 security.txt and a responsible-disclosure program.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/versuni.png
layout: provider
modified: '2026-07-21'
name: Versuni
nav: Providers
network: true
overview: 'Versuni is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Home Appliances, Kitchen Appliances, and Coffee.


  Versuni''s developer surface includes support, engineering blog, and 14 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 13.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.74
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  previous_composite: 14.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/versuni/versuni-2026-09-02T165753.png
security:
- kind: domain-security
  name: Versuni Domain Security
  slug: versuni-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Versuni Vulnerability Disclosure
  slug: versuni-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: versuni
tags:
- Company
- Consumer
- Home Appliances
- Kitchen Appliances
- Coffee
- Consumer Electronics
- Smart Home
- IoT
website: https://www.versuni.com
---
