---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
- group: commercial
  href: https://artifacts.apis.io/zuma/plans/zuma-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zuma-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/zuma/security/zuma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zuma-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getzuma.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.getzuma.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.getzuma.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.getzuma.com/faq
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getzuma.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getzuma.com/legal/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getzuma.com
- group: design
  href: https://artifacts.apis.io/zuma/lifecycle/zuma-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zuma-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/zuma/terms/zuma-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zuma-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zuma/privacy/zuma-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zuma-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/zuma/data-license/zuma-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zuma-data-license.yml
created: '2026-07-17'
description: Zuma (legally Resident Boost Inc., d/b/a Zuma) is an AI platform for the multifamily / apartment industry, best known for "Kelsey," an AI assistant with human back-up that handles renter engagement across the resident lifecycle. Kelsey automates leasing (responding to inquiries, qualifying prospects, and scheduling tours), rent collections (payment reminders, late-resident follow-up, and commitment tracking), move-outs (notices, inspections, and security-deposit handling), and inbound property calls via VoiceAI. Zuma integrates into property-management and CRM systems used by operators — Yardi, RealPage, Entrata, Knock, and Microsoft/Google calendars — to boost NOI and conversion. The company is backed by Andreessen Horowitz (a16z). Zuma does not currently publish a public developer API, developer portal, or API reference; this profile captures its public web, commercial, and operational surface.
image: https://cdn.prod.website-files.com/684b41f571798f3902e31265/68cb8f4d9a5c5980c39f6d24_OpenGraph%20-%20New%20Kelsey.png
layout: provider
modified: '2026-07-21'
name: Zuma
nav: Providers
network: true
overview: 'Zuma is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, PropTech, Multifamily, and Property Management.


  Zuma''s developer surface includes pricing, engineering blog, support, and 10 more developer resources.'
plans:
- name: Zuma Plans Pricing
  plan_count: 3
  slug: zuma-plans-pricing
random_paper: 5
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 17.9
      score: 10.0
      weight: 0.15
    base: 19.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.3
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 7.1
  previous_composite: 18.3
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zuma/zuma-2026-09-02T171857.png
security:
- kind: domain-security
  name: Zuma Domain Security
  slug: zuma-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zuma
tags:
- Company
- Real Estate
- PropTech
- Multifamily
- Property Management
- Artificial Intelligence
- Leasing
- Rent Collections
- Conversational AI
website: https://www.getzuma.com
---
