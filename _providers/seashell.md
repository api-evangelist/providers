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
- description: Provides marine data analytics APIs as described on the company site.
  name: Seashell API
  slug: seashell-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/seashell/llms/seashell-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/seashell-llms.txt
- group: other
  href: https://artifacts.apis.io/seashell/hosts/seashell-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/seashell-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://seashell.ai/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://seashell.ai/privacy-policy
- group: auth
  href: https://artifacts.apis.io/seashell/security/seashell-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seashell-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://seashell.ai/
coverage:
  checked: '2026-12-21'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract found on discovered hosts.
  evidence:
  - status: 0
    url: https://api.seashell.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: Seashell provides a cloud-based platform for marine data analytics, offering APIs that enable developers to integrate oceanographic data, vessel tracking, and environmental monitoring into their applications. The company focuses on delivering high‑quality, real‑time data streams and analytical tools for researchers, logistics firms, and environmental agencies. Their services include weather forecasting, sea‑state modeling, and compliance reporting, all accessible via RESTful endpoints with comprehensive documentation.
image: https://img1.wsimg.com/isteam/stock/ug0Ve6olKec6xP1lz
layout: provider
modified: '2026-12-21'
name: Seashell
nav: Providers
network: true
overview: Seashell is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marine, Data, Analytics, and Oceanography.
random_paper: 9
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 9.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.84
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Seashell Domain Security
  slug: seashell-domain-security
  summary_line: TLSv1.3 · HSTS
slug: seashell
tags:
- Company
- Marine
- Data
- Analytics
- Oceanography
website: https://seashell.ai/
---
