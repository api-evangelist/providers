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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides access to drug pricing, generic competition, and 340B exposure data.
  name: RxFinder API
  slug: rxfinder-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/rxfinder-ai/llms/rxfinder-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rxfinder-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/rxfinder-ai/hosts/rxfinder-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rxfinder-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/rxfinder-ai/vendors/rxfinder-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rxfinder-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rxfinder.ai/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rxfinder.ai/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/rxfinder-ai/security/rxfinder-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rxfinder-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rxfinder.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://rxfinder.ai/methodology
- group: company
  title: ''
  type: About
  url: https://rxfinder.ai/about
coverage:
  checked: '2026-11-23'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found on discovered hosts.
  evidence:
  - status: 404
    url: https://api.rxfinder.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: RxFinder.ai provides a data-driven platform that aggregates federal drug pricing, generic competition, and 340B exposure information for over 3,000 medications. Built for benefits consultants, employers, pharmacy directors, and health‑plan analysts, it lets users upload formulary data or paste drug lists to instantly see cost‑leak opportunities, shortage alerts, and coverage details. The service updates daily from CMS, FDA, and other public sources, offering transparent methodology and reproducible reports without requiring login for basic queries.
layout: provider
modified: '2026-11-23'
name: RxFinder.ai
nav: Providers
network: true
overview: 'RxFinder.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Pharmacy, Data Analytics, Benefits Consulting, and Drug Pricing.


  RxFinder.ai''s developer surface includes documentation and 8 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 12.1
      score: 6.0
      weight: 0.15
    base: 11.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.42
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RxFinder.ai Domain Security
  slug: rxfinder-ai-domain-security
  summary_line: TLSv1.3
slug: rxfinder-ai
tags:
- Healthcare
- Pharmacy
- Data Analytics
- Benefits Consulting
- Drug Pricing
website: https://rxfinder.ai/
---
