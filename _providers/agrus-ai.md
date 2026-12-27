---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
  score: 3.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Agrus.ai MCP server providing public read tools and one write tool.
  name: Agrus MCP
  slug: agrus-mcp
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/agrus-ai/plans/agrus-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agrus-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/agrus-ai/llms/agrus-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agrus-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/agrus-ai/mcp/agrus-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agrus-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/agrus-ai/hosts/agrus-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agrus-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/agrus-ai/vendors/agrus-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agrus-ai-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://agrus.ai/team/
- group: auth
  href: https://artifacts.apis.io/agrus-ai/security/agrus-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agrus-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agrus.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://mcp.agrus.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://agrus.ai/book/
- group: operate
  title: ''
  type: Support
  url: https://agrus.ai/contact/
- group: commercial
  title: ''
  type: Pricing
  url: https://agrus.ai/pricing/
created: '2026-11-01'
description: Agrus provides private LLM compliance engineering services, helping enterprises deploy AI agents within their own secure perimeter. Their offerings include compliance audits, self‑hosted LLM deployments, and industry‑specific solutions for healthcare, insurance, legal, private equity, and more. Agrus emphasizes data residency, security certifications such as HIPAA, SOC 2, ISO 27001, and compliance with regulations like the EU AI Act.
image: https://agrus.ai/opengraph-image?c28047ec10527269
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.agrus.ai.
  name: Agrus MCP Server
  slug: agrus-ai-mcp-yml
modified: '2026-11-01'
name: Agrus
nav: Providers
network: true
overview: 'Agrus is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Compliance, Enterprise, and Private-LLM.


  Agrus'' developer surface includes API reference, getting-started guide, support, pricing, and 8 more developer resources.'
plans:
- name: Agrus Plans Pricing
  plan_count: 5
  slug: agrus-ai-plans-pricing
random_paper: 33
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 19.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.02
  coverage:
    artifact_dirs: 9
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 76.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agrus-ai/agrus-ai-2026-12-08T091949.png
security:
- kind: domain-security
  name: Agrus Domain Security
  slug: agrus-ai-domain-security
  summary_line: TLSv1.3
slug: agrus-ai
tags:
- Company
- Artificial Intelligence
- Compliance
- Enterprise
- Private-LLM
website: https://agrus.ai/
---
