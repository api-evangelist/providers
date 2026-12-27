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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://yulife.com/
- group: company
  title: ''
  type: Blog
  url: https://yulife.com/blog/
- group: operate
  title: ''
  type: HelpCenter
  url: https://faq.yulife.com/
- group: operate
  title: ''
  type: Support
  url: https://faq.yulife.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://yulife.com/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://yulife.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://yulife.com/terms-of-use/
- group: auth
  href: https://artifacts.apis.io/yulife/security/yulife-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/yulife-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/yulife/well-known/yulife-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/yulife-well-known.yml
- group: auth
  href: https://artifacts.apis.io/yulife/security/yulife-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yulife-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/yulife/terms/yulife-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/yulife-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/yulife/compliance/yulife-compliance.yml
  title: ''
  type: Attestations
  url: compliance/yulife-compliance.yml
- group: other
  href: https://artifacts.apis.io/yulife/eligibility/yulife-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/yulife-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/yulife/data-license/yulife-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/yulife-data-license.yml
created: '2026-07-17'
description: YuLife is a London-founded (2016) technology-driven insurtech and employee benefits platform offering group life insurance, group health insurance, income protection and a gamified wellbeing app. Employees complete everyday wellness activities to earn YuCoin rewards, with access to an EAP, telemedicine and wellbeing apps such as Meditopia. A certified B Corp, YuLife insures 400k+ lives across the UK and US and sells to employers and brokers. It publishes no public developer API or portal; api.yulife.com is the internal app backend (issuer api.uk.yulife.com), and a Vanta Trust Center is at trust.yulife.com.
image: https://res.cloudinary.com/yu-life/image/upload/v1592578127/featured_images/og-image-home.png
layout: provider
modified: '2026-07-21'
name: Yulife
nav: Providers
network: true
overview: 'Yulife is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurtech, Insurance, Employee Benefits, and Wellbeing.


  Yulife''s developer surface includes engineering blog, support, pricing, and 11 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.33
      facet: regulatory
      mean: 16.6
      score: 18.8
      weight: 0.15
    base: 15.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.49
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 15.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 18.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/yulife/yulife-2026-09-02T171358.png
security:
- kind: domain-security
  name: Yulife Domain Security
  slug: yulife-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Yulife Trust Center
  slug: yulife-trust-center
  summary_line: trust center published
slug: yulife
tags:
- Company
- Insurtech
- Insurance
- Employee Benefits
- Wellbeing
- Group Life Insurance
- Health Insurance
- B Corp
website: https://yulife.com/
---
