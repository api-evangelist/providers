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
  url: https://ro.co
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ro.co/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ro.co/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://ro.co/contact-us/
- group: auth
  href: https://artifacts.apis.io/ro/well-known/ro-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ro-security.txt
- group: agent
  href: https://artifacts.apis.io/ro/well-known/ro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ro-well-known.yml
- group: auth
  href: https://artifacts.apis.io/ro/security/ro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ro-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ro/security/ro-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ro-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://hackerone.com/ro
- group: commercial
  href: https://artifacts.apis.io/ro/terms/ro-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ro-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ro/privacy/ro-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ro-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ro/eligibility/ro-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ro-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ro/ai-preferences/ro-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ro-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ro/data-license/ro-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ro-data-license.yml
created: '2026-07-17'
description: Ro (ro.co) is a direct-to-consumer telehealth company that connects patients with US-licensed healthcare providers entirely online, offering prescription treatment, provider visits, and pharmacy fulfillment across categories including men's and women's health, weight management (Ro Body), dermatology (Ro Derm), hair loss, fertility (Ro Fertility), and sexual health. Ro deliberately operates a "Zero-API" vertically integrated online-visit experience and does not publish a public developer API, SDKs, or a developer portal; its only public machine-readable surface is a security posture (RFC 9116 security.txt and a HackerOne vulnerability disclosure program). Ro is backed by Canaan Partners, General Catalyst, and Initialized Capital.
image: https://ro.co/rocostatic/images/og-image.jpg
layout: provider
modified: '2026-07-21'
name: Ro
nav: Providers
network: true
overview: 'Ro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Telehealth, Healthcare, Digital Health, and Pharmacy.


  Ro''s developer surface includes support and 13 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 12.1
      score: 17.6
      weight: 0.15
    base: 13.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.2
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 14.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ro Domain Security
  slug: ro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ro Vulnerability Disclosure
  slug: ro-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: ro
tags:
- Company
- Telehealth
- Healthcare
- Digital Health
- Pharmacy
- Direct to Consumer
- Weight Management
- Fertility
website: https://ro.co
---
