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
- group: agent
  href: https://artifacts.apis.io/koreanpulse-dev/llms/koreanpulse-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/koreanpulse-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/koreanpulse-dev/hosts/koreanpulse-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/koreanpulse-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/koreanpulse-dev/vendors/koreanpulse-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/koreanpulse-dev-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/whdrnr2583-cmd/koreanpulse/blob/main/docs/SELF_HOSTING.md
- group: auth
  href: https://artifacts.apis.io/koreanpulse-dev/security/koreanpulse-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/koreanpulse-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://koreanpulse.dev/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://koreanpulse.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://koreanpulse.dev/privacy
coverage:
  checked: '2026-11-14'
  detail: No OpenAPI/AsyncAPI/GraphQL spec found; attempts to fetch common spec URLs returned 405 Method Not Allowed.
  evidence:
  - status: 405
    url: https://api.koreanpulse.dev/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-14'
description: koreanpulse provides Korean stock market intelligence for AI assistants, translating and classifying DART filings, KOSPI/KOSDAQ data, and foreign‑holder disclosures into English. It offers a free daily snapshot and a paid MCP server that tags activist and foreign‑holder filings, enabling AI tools to surface relevant Korean market information without handling raw Korean text.
image: https://koreanpulse.dev/opengraph-image?6f0b0fb1b2e5c17d
layout: provider
modified: '2026-11-14'
name: koreanpulse
nav: Providers
network: true
overview: 'koreanpulse is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Korean, Stocks, Markets, Artificial Intelligence, and Data.


  koreanpulse''s developer surface includes documentation and 7 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 10.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.89
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/koreanpulse-dev/koreanpulse-dev-2026-12-08T223347.png
security:
- kind: domain-security
  name: koreanpulse Domain Security
  slug: koreanpulse-dev-domain-security
  summary_line: TLSv1.3 · HSTS
slug: koreanpulse-dev
tags:
- Korean
- Stocks
- Markets
- Artificial Intelligence
- Data
website: https://koreanpulse.dev/
---
