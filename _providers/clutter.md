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
artifact_total: 1
common:
- group: other
  title: Iron Mountain
  type: ParentCompany
  url: https://apis.io/providers/iron-mountain/
- group: company
  title: ''
  type: Website
  url: https://www.clutter.com
- group: operate
  title: ''
  type: Support
  url: https://www.clutter.com/help
- group: commercial
  title: ''
  type: Pricing
  url: https://www.clutter.com/book/storage
- group: start
  title: ''
  type: SignUp
  url: https://account.clutter.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.clutter.com/legal/terms_of_service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clutter.com/legal/privacy_policy
- group: auth
  href: https://artifacts.apis.io/clutter/security/clutter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clutter-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/clutter/terms/clutter-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clutter-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clutter/privacy/clutter-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clutter-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clutter/eligibility/clutter-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clutter-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/clutter/ai-preferences/clutter-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/clutter-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/clutter/data-license/clutter-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clutter-data-license.yml
created: '2026-07-17'
description: Clutter is a full-service, on-demand storage and moving company (clutter.com) that picks up, professionally packs and photo-catalogs customers' belongings, stores them in secure 24/7-monitored warehouses, and redelivers individual items on demand. Founded in 2013 and once a SoftBank-backed unicorn, Clutter merged with MakeSpace and was acquired by Iron Mountain in 2023; it now operates as "Clutter by Iron Mountain" serving major US metros and Toronto. This is a consumer-facing services company with a customer account portal and booking flow but no public developer program or API; the record is maintained in the API Evangelist network for company/portfolio tracking.
image: https://www.clutter.com/packs/media/images/www/windows_social-9f2d978c52e740dcad36ff105f9fec5a.jpg
layout: provider
modified: '2026-07-18'
name: Clutter
nav: Providers
network: true
overview: 'Clutter is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Storage, Moving, and Logistics.


  Clutter''s developer surface includes support, pricing, signup flow, and 10 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 15.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.16
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 15.2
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
screenshot: https://apis.io/screenshots/clutter/clutter-2026-07-25T205744.png
security:
- kind: domain-security
  name: Clutter Domain Security
  slug: clutter-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: clutter
tags:
- Company
- Consumer
- Storage
- Moving
- Logistics
- On-Demand
- Warehousing
- Iron Mountain
website: https://www.clutter.com
---
