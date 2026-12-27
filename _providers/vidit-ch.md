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
    agent_card: conformant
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
    mcp_registry_listing: listed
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
  score: 12.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/vidit-ch/llms/vidit-ch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vidit-ch-llms.txt
- group: other
  href: https://artifacts.apis.io/vidit-ch/a2a/vidit-ch-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/vidit-ch-a2a.yml
- group: agent
  href: https://artifacts.apis.io/vidit-ch/mcp/vidit-ch-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vidit-ch-mcp.yml
- group: agent
  href: https://artifacts.apis.io/vidit-ch/well-known/vidit-ch-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vidit-ch-well-known.yml
- group: other
  href: https://artifacts.apis.io/vidit-ch/hosts/vidit-ch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vidit-ch-hosts.yml
- group: auth
  href: https://artifacts.apis.io/vidit-ch/security/vidit-ch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vidit-ch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vidit.ch/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vidit.ch/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vidit.ch/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mcp.vidit.ch/
created: '2026-11-28'
description: vidit is a Swiss-based AI agent platform that connects professional experts, such as tax advisors, to automated workflows. The service offers validated answers and quotes for professional review, ensuring that decisions requiring human expertise are not made solely by AI. Currently in a test phase in Switzerland, the public demo provides AI-generated drafts without professional validation, while the full system will integrate named experts for final responses.
layout: provider
mcp_servers:
- description: Remote MCP server at vidit.ch.
  name: vidit MCP Server
  slug: vidit-ch-mcp-yml
modified: '2026-11-28'
name: vidit
nav: Providers
network: true
overview: vidit is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Finance, Switzerland, Tax, and Agents.
random_paper: 32
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 10.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.68
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: vidit Domain Security
  slug: vidit-ch-domain-security
  summary_line: TLSv1.3 · DMARC
slug: vidit-ch
tags:
- Artificial Intelligence
- Finance
- Switzerland
- Tax
- Agents
website: https://vidit.ch/
---
