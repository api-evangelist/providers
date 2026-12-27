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
  score: 4.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/learnthedao-com/llms/learnthedao-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/learnthedao-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/learnthedao-com/mcp/learnthedao-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/learnthedao-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/learnthedao-com/hosts/learnthedao-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/learnthedao-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/learnthedao-com/vendors/learnthedao-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/learnthedao-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://learnthedao.com/privacy
- group: auth
  href: https://artifacts.apis.io/learnthedao-com/security/learnthedao-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/learnthedao-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://learnthedao.com/
coverage:
  checked: '2026-11-15'
  detail: API reference redirects to a login page, blocking public access
  evidence:
  - status: 307
    url: https://learnthedao.com/api
  reason: auth-required
  state: gated
created: '2026-11-15'
description: Learn the Dao is an app that helps users memorize the Tao Te Ching through spaced repetition. It stores minimal usage data tied to a random ID, without personal identifiers, and does not sell or email users unless requested. The service tracks practice sessions, scores, and progress anonymously, using analytics for improvement while respecting privacy.
layout: provider
mcp_servers:
- description: Remote MCP server at learnthedao.com.
  name: Learn the Dao MCP Server
  slug: learnthedao-com-mcp-yml
modified: '2026-11-15'
name: Learn the Dao
nav: Providers
network: true
overview: Learn the Dao is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 3
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 6.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.99
  coverage:
    artifact_dirs: 9
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/learnthedao-com/learnthedao-com-2026-12-08T224231.png
security:
- kind: domain-security
  name: Learn the Dao Domain Security
  slug: learnthedao-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: learnthedao-com
tags:
- Company
website: https://learnthedao.com/
---
