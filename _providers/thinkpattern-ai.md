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
  href: https://artifacts.apis.io/thinkpattern-ai/llms/thinkpattern-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thinkpattern-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/thinkpattern-ai/mcp/thinkpattern-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/thinkpattern-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/thinkpattern-ai/hosts/thinkpattern-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thinkpattern-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/thinkpattern-ai/vendors/thinkpattern-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thinkpattern-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thinkpattern.ai/site/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thinkpattern.ai/site/privacy.html
- group: auth
  href: https://artifacts.apis.io/thinkpattern-ai/security/thinkpattern-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thinkpattern-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thinkpattern.ai/
coverage:
  checked: '2026-11-26'
  detail: No public API documentation or machine‑readable contract was found on the provider’s site.
  evidence:
  - status: 200
    url: https://thinkpattern.ai/
  reason: no-developer-program
  state: none
created: '2026-11-26'
description: ThinkPattern provides an almanac of news stories, aggregating coverage from multiple outlets and presenting concise summaries of who is involved and their positions. The service offers a calm daily read, free of advertisements and without requiring user accounts, aiming to keep readers informed with unbiased, aggregated information across the web.
image: https://thinkpattern.ai/assets/og-default.png
layout: provider
mcp_servers:
- description: Remote MCP server at thinkpattern.ai.
  name: ThinkPattern MCP Server
  slug: thinkpattern-ai-mcp-yml
modified: '2026-11-26'
name: ThinkPattern
nav: Providers
network: true
overview: ThinkPattern is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 35
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 8.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.41
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ThinkPattern Domain Security
  slug: thinkpattern-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: thinkpattern-ai
tags:
- Company
website: https://thinkpattern.ai/
---
