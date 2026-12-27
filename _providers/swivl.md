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
- group: auth
  href: https://artifacts.apis.io/swivl/security/swivl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swivl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tryswivl.com/
- group: company
  title: ''
  type: Blog
  url: https://www.tryswivl.com/blog
- group: build
  title: ''
  type: Integrations
  url: https://www.tryswivl.com/integrations
- group: start
  title: ''
  type: SignUp
  url: https://www.tryswivl.com/signup
- group: start
  title: ''
  type: Login
  url: https://www.tryswivl.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tryswivl.com/legal/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tryswivl.com/legal/privacy
- group: commercial
  href: https://artifacts.apis.io/swivl/terms/swivl-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/swivl-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/swivl/privacy/swivl-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/swivl-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/swivl/eligibility/swivl-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/swivl-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/swivl/data-license/swivl-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/swivl-data-license.yml
created: '2026-07-17'
description: swivl is an AI automation platform built specifically for the self-storage industry. It combines a unified CRM and contact center that consolidates calls, texts, emails, and chats with AI agents for sales, billing, support, and review management, plus a tenant mobile app (Spot) for access codes, payments, and referrals. Its self-storage natural-language model is trained on hundreds of thousands of customer conversations and serves 3,500+ locations. Founded in New York City and backed by Techstars, swivl advertises open APIs and integrations with major self-storage management systems, but publishes no public developer portal, API reference, or machine-readable API specification.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/swivl.png
layout: provider
modified: '2026-07-21'
name: swivl
nav: Providers
network: true
overview: 'swivl is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Self Storage, PropTech, Artificial Intelligence, and CRM.


  swivl''s developer surface includes engineering blog, signup flow, and 10 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 17.9
      score: 9.0
      weight: 0.15
    base: 14.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.75
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.7
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/swivl/swivl-2026-09-02T161420.png
security:
- kind: domain-security
  name: swivl Domain Security
  slug: swivl-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: swivl
tags:
- Company
- Self Storage
- PropTech
- Artificial Intelligence
- CRM
- Contact Center
- Automation
- Conversational AI
website: https://www.tryswivl.com/
---
