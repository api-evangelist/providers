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
  href: https://artifacts.apis.io/modelsagree-com/llms/modelsagree-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/modelsagree-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/modelsagree-com/mcp/modelsagree-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/modelsagree-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/modelsagree-com/hosts/modelsagree-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/modelsagree-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/modelsagree-com/vendors/modelsagree-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/modelsagree-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/modelsagree-com/security/modelsagree-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/modelsagree-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://modelsagree.com/
coverage:
  checked: '2026-11-19'
  detail: The provider's website does not expose any developer documentation or API endpoints.
  evidence:
  - status: 200
    url: https://modelsagree.com
  reason: no-developer-program
  state: none
created: '2026-11-19'
description: Models Agree aggregates AI model recommendations by asking top large language models (ChatGPT, Claude, Gemini, Grok) the same product and software questions, then presenting the consensus and points of disagreement. It covers over 1,600 categories and 7,000 tools, updating rankings on demand to reflect current usage and opinions.
image: https://modelsagree.com/og/default.png
layout: provider
mcp_servers:
- description: Remote MCP server at modelsagree.com.
  name: Models Agree MCP Server
  slug: modelsagree-com-mcp-yml
modified: '2026-11-19'
name: Models Agree
nav: Providers
network: true
overview: Models Agree is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Comparison, Rankings, Software, and Models.
random_paper: 4
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 5.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.57
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 3.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Models Agree Domain Security
  slug: modelsagree-com-domain-security
  summary_line: TLSv1.3
slug: modelsagree-com
tags:
- Artificial Intelligence
- Comparison
- Rankings
- Software
- Models
website: https://modelsagree.com/
---
