---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/viseon-io/plans/viseon-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/viseon-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/viseon-io/llms/viseon-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/viseon-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/viseon-io/mcp/viseon-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/viseon-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/viseon-io/well-known/viseon-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/viseon-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/viseon-io/hosts/viseon-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/viseon-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/viseon-io/vendors/viseon-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/viseon-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://viseon.io/terms/
- group: commercial
  title: ''
  type: Pricing
  url: https://viseon.io/pricing/
- group: auth
  href: https://artifacts.apis.io/viseon-io/security/viseon-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/viseon-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://viseon.io/
created: '2026-11-28'
description: VISEON provides a semantic intelligence platform that acts as a control plane for enterprise AI, offering data assurance, catalog management, and MCP gateway services. The company focuses on delivering governed, auditable AI results, enabling autonomous engines and LLMs to access curated knowledge graphs and semantic data with consistent guardrails. VISEON aims to bridge complex technology and practical business needs, driving growth through innovative AI and data solutions.
image: https://viseon.io/wp-content/uploads/2025/09/viseon-logo-li.webp
layout: provider
mcp_servers:
- description: Remote MCP server at viseon.io.
  name: VISEON MCP Server
  slug: viseon-io-mcp-yml
modified: '2026-11-28'
name: VISEON
nav: Providers
network: true
overview: 'VISEON is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Semantic Intelligence, Data Assurance, and Enterprise.


  VISEON''s developer surface includes pricing and 9 more developer resources.'
plans:
- name: VISEON Plans Pricing
  plan_count: 7
  slug: viseon-io-plans-pricing
random_paper: 1
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 14.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.91
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: VISEON Domain Security
  slug: viseon-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: viseon-io
tags:
- Company
- Artificial Intelligence
- Semantic Intelligence
- Data Assurance
- Enterprise
website: https://viseon.io/
---
