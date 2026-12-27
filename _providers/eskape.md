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
- description: Subscriber API providing football odds, fixtures, pricing, and live updates via SignalR.
  name: ESKape Sportsbook Feed API
  slug: eskape-sportsbook-feed-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/eskape/hosts/eskape-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eskape-hosts.yml
- group: auth
  href: https://artifacts.apis.io/eskape/security/eskape-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eskape-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eskape.pro/feed
- group: start
  title: ''
  type: DeveloperPortal
  url: https://eskape.pro
- group: docs
  title: ''
  type: Documentation
  url: https://eskape.pro
- group: docs
  title: ''
  type: APIReference
  url: https://eskape.pro/openapi/public.json
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eskape.pro/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eskape.pro/privacy
- group: commercial
  href: https://artifacts.apis.io/eskape/terms/eskape-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eskape-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eskape/privacy/eskape-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eskape-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/eskape/eligibility/eskape-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/eskape-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/eskape/ai-preferences/eskape-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/eskape-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/eskape/data-license/eskape-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/eskape-data-license.yml
created: '2026-10-23'
description: ESKape Sportsbook Feed provides a B2B football odds API for licensed betting operators and platforms. It offers RESTful JSON endpoints for pre‑match odds, risk management, and live updates via SignalR on paid plans. The free 90‑day plan includes access to the full pre‑match catalogue, with quota limits and clear error handling. Designed for business‑to‑business integration, it is not for private individuals or consumer betting sites.
image: https://eskape.pro/brand/og-card.png
layout: provider
modified: '2026-10-23'
name: ESKape Sportsbook Feed
nav: Providers
network: true
overview: 'ESKape Sportsbook Feed is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Sportsbook, Odds API, B2B, Football, and Betting.


  ESKape Sportsbook Feed''s developer surface includes documentation, API reference, and 11 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 18.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.45
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/eskape/eskape-2026-11-03T131617.png
security:
- kind: domain-security
  name: ESKape Sportsbook Feed Domain Security
  slug: eskape-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: eskape
tags:
- Sportsbook
- Odds API
- B2B
- Football
- Betting
website: https://eskape.pro/feed
---
