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
- group: company
  title: ''
  type: Website
  url: https://www.sonder.com/
- group: operate
  title: ''
  type: Support
  url: https://www.sonder.com/help
- group: company
  title: ''
  type: Blog
  url: https://blog.sonder.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sonder.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sonder.com/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://www.sonder.com/security
- group: auth
  href: https://artifacts.apis.io/sonder/security/sonder-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sonder-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sonder/security/sonder-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sonder-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/sonder/terms/sonder-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sonder-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sonder/privacy/sonder-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sonder-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sonder/eligibility/sonder-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sonder-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/sonder/data-license/sonder-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sonder-data-license.yml
created: '2026-07-17'
description: Sonder is a hospitality company that designs, leases, and operates a global portfolio of boutique, design-forward apartment-style accommodations and hotels for short- and extended-stay travelers. Guests book directly through Sonder's website and mobile app, where a tech-enabled experience spans contactless check-in, in-app service requests, and 24/7 local support across cities in North America, Europe, and the Middle East. In 2024 Sonder entered a long-term licensing agreement with Marriott that lists its properties in the Marriott Bonvoy program. The company is publicly traded and was backed by venture investors including Greylock. Sonder publishes no public developer API; the only machine-facing surface documented here is its responsible security-disclosure program and the site's domain-security posture.
image: https://assets.sonder.com/assets/www/sonder-green-6cf7bab8f6abbe7ed6740ab2f7628c0d4cc75244ad4e3f7c85d778237465905d.png
layout: provider
modified: '2026-07-21'
name: Sonder
nav: Providers
network: true
overview: 'Sonder is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Hospitality, Travel, and Lodging.


  Sonder''s developer surface includes support, engineering blog, and 10 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 13.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.26
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sonder/sonder-2026-10-11T192855.png
security:
- kind: domain-security
  name: Sonder Domain Security
  slug: sonder-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Sonder Vulnerability Disclosure
  slug: sonder-vulnerability-disclosure
  summary_line: contact published
slug: sonder
tags:
- Company
- Consumer
- Hospitality
- Travel
- Lodging
- Short-Term Rental
- Accommodation
website: https://www.sonder.com/
---
