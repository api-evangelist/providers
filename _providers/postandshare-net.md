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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 5.4
  scored_at: '2026-12-26'
api_count: 1
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/postandshare-net/rules/postandshare-net-rules.yml
  title: ''
  type: Spectral
  url: rules/postandshare-net-rules.yml
- group: design
  href: https://artifacts.apis.io/postandshare-net/errors/postandshare-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/postandshare-net-problem-types.yml
- group: design
  href: https://artifacts.apis.io/postandshare-net/conformance/postandshare-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/postandshare-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/postandshare-net/llms/postandshare-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/postandshare-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/postandshare-net/mcp/postandshare-net-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/postandshare-net-mcp.yml
- group: other
  href: https://artifacts.apis.io/postandshare-net/hosts/postandshare-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/postandshare-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/postandshare-net/vendors/postandshare-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/postandshare-net-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://postandshare.net/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://postandshare.net/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/postandshare-net/security/postandshare-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/postandshare-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://postandshare.net/
coverage:
  checked: '2026-11-21'
  detail: OpenAPI spec at https://api.postandshare.net/openapi.json describes an unrelated "Agent Rail API" and does not belong to Postandshare.
  evidence:
  - status: 200
    url: https://api.postandshare.net/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: PostandShare is a health and nutrition blog founded by Chimaobi Kanu, offering personal experience, science‑backed articles, calculators, and tools to help readers manage diet, fitness, and wellness. The site provides practical guidance on blood‑sugar management, weight loss, protein needs, and lifestyle habits, aiming to empower individuals to make informed decisions about their health.
layout: provider
mcp_servers:
- description: Remote MCP server at api.postandshare.net.
  name: PostandShare MCP Server
  slug: postandshare-net-mcp-yml
modified: '2026-11-21'
name: PostandShare
nav: Providers
network: true
overview: 'PostandShare publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Nutrition, Wellness, Fitness, and Blog.


  The PostandShare catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: PostandShare API Rules
  rule_count: 33
  severity_counts:
    error: 29
    hint: 0
    info: 2
    warn: 2
  slug: postandshare-net-rules
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 12.1
      score: 13.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 11.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.56
  coverage:
    artifact_dirs: 13
    catalog_earned: 29.5
    catalog_earned_first_party: 0.0
    catalog_gap: 85.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.6
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: PostandShare Domain Security
  slug: postandshare-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: postandshare-net
tags:
- Health
- Nutrition
- Wellness
- Fitness
- Blog
website: https://postandshare.net/
---
