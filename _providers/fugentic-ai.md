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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/fugentic-ai/llms/fugentic-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fugentic-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/fugentic-ai/well-known/fugentic-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fugentic-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/fugentic-ai/hosts/fugentic-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fugentic-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/fugentic-ai/vendors/fugentic-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fugentic-ai-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://fugentic.ai/sign-up
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fugentic.ai/about/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://fugentic.ai/blog
- group: auth
  href: https://artifacts.apis.io/fugentic-ai/security/fugentic-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fugentic-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fugentic.ai/
coverage:
  checked: '2026-11-09'
  detail: OpenAPI spec at https://api.fugentic.ai/openapi.json requires authentication (401 Unauthorized)
  evidence:
  - status: 401
    url: https://api.fugentic.ai/openapi.json
  reason: auth-required
  state: gated
created: '2026-11-08'
description: Fugentic provides a no‑code platform that lets businesses expose their products and pricing as an AI‑ready MCP server. Companies can list what they sell, set charges, and make the data discoverable by AI agents, enabling automated customer interactions without writing code. The service is hosted, searchable, and integrates with AI agent finders to boost visibility.
image: https://fugentic.ai/en/opengraph-image?0d01230b05d68923
layout: provider
modified: '2026-11-08'
name: Fugentic
nav: Providers
network: true
overview: 'Fugentic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, No-Code, MCP, Business, and Platform.


  Fugentic''s developer surface includes signup flow, engineering blog, and 7 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 15.1
      score: 4.5
      weight: 0.15
    base: 9.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.23
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fugentic-ai/fugentic-ai-2026-12-08T210956.png
security:
- kind: domain-security
  name: Fugentic Domain Security
  slug: fugentic-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fugentic-ai
tags:
- Artificial Intelligence
- No-Code
- MCP
- Business
- Platform
website: https://fugentic.ai/
---
