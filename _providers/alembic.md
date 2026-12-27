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
  href: https://artifacts.apis.io/alembic/hosts/alembic-hosts.yml
  title: ''
  type: Hosts
  url: hosts/alembic-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://alembic.com/terms
- group: auth
  title: ''
  type: Security
  url: https://alembic.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://alembic.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://alembic.com/news
- group: company
  title: ''
  type: Blog
  url: https://alembic.com/blog
- group: auth
  href: https://artifacts.apis.io/alembic/security/alembic-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/alembic-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/alembic/security/alembic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alembic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://alembic.com/
- group: commercial
  href: https://artifacts.apis.io/alembic/terms/alembic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/alembic-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/alembic/privacy/alembic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/alembic-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/alembic/eligibility/alembic-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/alembic-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/alembic/ai-preferences/alembic-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/alembic-ai-preferences.yml
created: '2026-09-24'
description: Alembic offers an enterprise causal AI platform that models cause‑and‑effect across marketing, sales, pricing, supply and operations. It provides decision‑grade intelligence for CEOs, CFOs, COOs, CMOs and other senior leaders, enabling real‑time simulation of strategic choices and proof of what drives growth.
image: https://cdn.sanity.io/images/8dklkuhz/production/33ce3d4c505c58a645ece94772a71fea58ecad98-1200x630.png
layout: provider
modified: '2026-09-24'
name: Alembic
nav: Providers
network: true
overview: 'Alembic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Causal AI, Decision Intelligence, and Business Intelligence.


  Alembic''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 11.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.79
  coverage:
    artifact_dirs: 14
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 41.1
    operational_transparency: 9.5
  previous_composite: 12.8
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/alembic/alembic-2026-10-11T093553.png
security:
- kind: domain-security
  name: Alembic Domain Security
  slug: alembic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Alembic Vulnerability Disclosure
  slug: alembic-vulnerability-disclosure
  summary_line: no policy recorded
slug: alembic
tags:
- Causal AI
- Decision Intelligence
- Business Intelligence
website: https://alembic.com/
---
