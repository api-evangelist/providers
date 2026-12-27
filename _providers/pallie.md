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
  href: https://artifacts.apis.io/pallie/hosts/pallie-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pallie-hosts.yml
- group: other
  href: https://artifacts.apis.io/pallie/vendors/pallie-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pallie-vendors.yml
- group: auth
  href: https://artifacts.apis.io/pallie/security/pallie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pallie-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pallie.ai
- group: docs
  title: ''
  type: Documentation
  url: https://pallie.ai/docs
- group: company
  title: ''
  type: Blog
  url: https://pallie.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://pallie.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pallie.ai/terms
- group: start
  title: ''
  type: GettingStarted
  url: https://pallie.ai/getting-started
- group: commercial
  href: https://artifacts.apis.io/pallie/terms/pallie-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pallie-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pallie/eligibility/pallie-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pallie-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pallie/ai-preferences/pallie-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pallie-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pallie/data-license/pallie-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pallie-data-license.yml
created: '2026-10-24'
description: Pallie is an AI‑powered personal companion that helps users improve well‑being, increase daily activity, manage stress, and reduce loneliness. Available across iMessage, web chat, Facebook, Telegram, and WhatsApp, Pallie offers hyper‑personalized interactions, leveraging conversational AI to support mental health and lifestyle goals.
image: https://pallie.ai/opengraph-image.jpg
layout: provider
modified: '2026-10-24'
name: Pallie
nav: Providers
network: true
overview: 'Pallie is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Personal Companion, Mental Health, and Productivity.


  Pallie''s developer surface includes documentation, engineering blog, pricing, getting-started guide, and 9 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 5.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 12.1
      score: 0.8
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.25
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pallie/pallie-2026-11-03T140902.png
security:
- kind: domain-security
  name: Pallie Domain Security
  slug: pallie-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pallie
tags:
- Company
- Artificial Intelligence
- Personal Companion
- Mental Health
- Productivity
website: https://pallie.ai
---
