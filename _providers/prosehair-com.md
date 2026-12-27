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
api_count: 1
apis:
- description: Prose provides a personalized haircare and skincare platform; API details are not publicly documented.
  name: Prose API
  slug: prose-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/prosehair-com/hosts/prosehair-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/prosehair-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://prose.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://prose.com/privacy
- group: auth
  href: https://artifacts.apis.io/prosehair-com/security/prosehair-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prosehair-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.prosehair.com
- group: commercial
  href: https://artifacts.apis.io/prosehair-com/terms/prosehair-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/prosehair-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/prosehair-com/privacy/prosehair-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/prosehair-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/prosehair-com/eligibility/prosehair-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/prosehair-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/prosehair-com/ai-preferences/prosehair-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/prosehair-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/prosehair-com/data-license/prosehair-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/prosehair-com-data-license.yml
created: '2026-10-25'
description: Prose provides personalized haircare and skincare products through a custom formulation platform. Customers complete a free consultation to receive formulas tailored to their hair type, skin concerns, and lifestyle. The service combines a digital questionnaire with proprietary algorithms to create bespoke products, shipped directly to consumers. Prose emphasizes science‑backed ingredients, sustainability, and a subscription model for ongoing product delivery.
layout: provider
modified: '2026-10-25'
name: Prose
nav: Providers
network: true
overview: Prose is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hair Care, Skincare, Personalization, and Subscription.
random_paper: 17
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.92
  coverage:
    artifact_dirs: 12
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.9
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/prosehair-com/prosehair-com-2026-11-03T141641.png
security:
- kind: domain-security
  name: Prose Domain Security
  slug: prosehair-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: prosehair-com
tags:
- Company
- Hair Care
- Skincare
- Personalization
- Subscription
website: https://www.prosehair.com
---
