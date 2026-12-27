---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
api_count: 1
apis:
- description: People counting API providing occupancy monitoring and analytics.
  name: Ariadnemaps API
  slug: ariadnemaps-api
artifact_total: 3
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.ariadne.inc/feed.xml
- group: commercial
  href: https://artifacts.apis.io/ariadnemaps/plans/ariadnemaps-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ariadnemaps-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/ariadnemaps/llms/ariadnemaps-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ariadnemaps-llms.txt
- group: other
  href: https://artifacts.apis.io/ariadnemaps/hosts/ariadnemaps-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ariadnemaps-hosts.yml
- group: other
  href: https://artifacts.apis.io/ariadnemaps/vendors/ariadnemaps-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ariadnemaps-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ariadne.inc/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ariadne.inc/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ariadne.inc/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.ariadne.inc/login
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ariadne.inc/get-started/
- group: auth
  href: https://artifacts.apis.io/ariadnemaps/security/ariadnemaps-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ariadnemaps-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ariadne.inc
- group: commercial
  href: https://artifacts.apis.io/ariadnemaps/terms/ariadnemaps-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ariadnemaps-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ariadnemaps/privacy/ariadnemaps-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ariadnemaps-privacy-policy.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://equityzen.com/company/ariadnemaps
  reason: no-developer-program
  state: none
created: '2026-09-26'
description: Ariadnemaps provides a privacy‑first people counting platform that uses hybrid fusion of phone‑signal sensing and time‑of‑flight depth sensors to deliver sub‑meter accuracy without cameras or personal data. The solution offers real‑time occupancy monitoring, queue management, and visitor flow analytics for venues such as retail stores, airports, and smart cities, complying with GDPR and EU AI Act requirements.
image: https://www.ariadne.inc/og/default.png
layout: provider
modified: '2026-10-06'
name: Ariadnemaps
nav: Providers
network: true
overview: 'Ariadnemaps is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, People Counting, Privacy First, IoT, and Analytics.


  Ariadnemaps'' developer surface includes pricing, getting-started guide, and 12 more developer resources.'
plans:
- name: Ariadnemaps Plans Pricing
  plan_count: 1
  slug: ariadnemaps-plans-pricing
random_paper: 37
score:
  band: emerging
  composite: 20.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 21.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.27
  coverage:
    artifact_dirs: 12
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 20.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ariadnemaps/ariadnemaps-2026-10-11T100243.png
security:
- kind: domain-security
  name: Ariadnemaps Domain Security
  slug: ariadnemaps-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ariadnemaps
tags:
- Company
- People Counting
- Privacy First
- IoT
- Analytics
website: https://www.ariadne.inc
---
