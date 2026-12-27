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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/curated-network/llms/curated-network-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/curated-network-llms.txt
- group: agent
  href: https://artifacts.apis.io/curated-network/well-known/curated-network-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/curated-network-well-known.yml
- group: other
  href: https://artifacts.apis.io/curated-network/hosts/curated-network-hosts.yml
  title: ''
  type: Hosts
  url: hosts/curated-network-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://curated.network/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://curated.network/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://curated.network/legal/privacy
- group: start
  title: ''
  type: Login
  url: https://curated.network/sign-in
- group: auth
  href: https://artifacts.apis.io/curated-network/security/curated-network-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/curated-network-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://curated.network/
- group: other
  title: ''
  type: Image
  url: https://curated.network/opengraph-image-pwu6ef/banner?893ab652a04c0664
- group: commercial
  href: https://artifacts.apis.io/curated-network/terms/curated-network-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/curated-network-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/curated-network/privacy/curated-network-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/curated-network-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/curated-network/eligibility/curated-network-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/curated-network-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/curated-network/ai-preferences/curated-network-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/curated-network-ai-preferences.yml
coverage:
  checked: '2026-11-05'
  detail: MCP endpoint returned 405 Method Not Allowed, no OpenAPI, AsyncAPI, GraphQL, or other spec found.
  evidence:
  - status: 405
    url: https://api.curated.network/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-05'
description: Curated provides human‑curated recommendation lists for books, restaurants, software and more. Users create and share lists with personal notes, ensuring recommendations stay current and trustworthy. The platform emphasizes community‑driven content, easy sharing, and a clean UI for discovering the things people love.
image: https://curated.network/opengraph-image-pwu6ef/banner?893ab652a04c0664
layout: provider
modified: '2026-11-05'
name: Curated
nav: Providers
network: true
overview: 'Curated is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Recommendations, Community, List, and Curated.


  Curated''s developer surface includes support and 13 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 14.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.58
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Curated Domain Security
  slug: curated-network-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: curated-network
tags:
- Company
- Recommendations
- Community
- List
- Curated
website: https://curated.network/
---
