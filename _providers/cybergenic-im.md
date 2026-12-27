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
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/cybergenic-im/llms/cybergenic-im-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cybergenic-im-llms.txt
- group: agent
  href: https://artifacts.apis.io/cybergenic-im/mcp/cybergenic-im-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cybergenic-im-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cybergenic-im/well-known/cybergenic-im-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cybergenic-im-well-known.yml
- group: other
  href: https://artifacts.apis.io/cybergenic-im/hosts/cybergenic-im-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cybergenic-im-hosts.yml
- group: other
  href: https://artifacts.apis.io/cybergenic-im/vendors/cybergenic-im-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cybergenic-im-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cybergenic.im/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cybergenic.im/legal/privacy
- group: company
  title: ''
  type: Blog
  url: https://cybergenic.im/blog
- group: auth
  href: https://artifacts.apis.io/cybergenic-im/security/cybergenic-im-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cybergenic-im-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cybergenic.im/
coverage:
  checked: '2026-11-04'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found; only MCP endpoint is available.
  evidence:
  - status: 405
    url: https://cybergenic.im/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-04'
description: Cybergenic is an autonomous cancer research engine that reasons across cancer genomics, drugs, clinical trials, and scientific literature in real time. It generates cited hypotheses, shows its computational work, and aims to accelerate oncology discoveries by integrating vast biomedical data sources into a coherent, interactive platform for researchers and clinicians.
image: https://cybergenic.im/opengraph-image
layout: provider
mcp_servers:
- description: Remote MCP server at cybergenic.im.
  name: Cybergenic MCP Server
  slug: cybergenic-im-mcp-yml
modified: '2026-11-04'
name: Cybergenic
nav: Providers
network: true
overview: 'Cybergenic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Oncology, Genomics, Data Integration, and Research Platform.


  Cybergenic''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 9.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.78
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
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 8.8
  provenance:
    mcp: first-party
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
security:
- kind: domain-security
  name: Cybergenic Domain Security
  slug: cybergenic-im-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cybergenic-im
tags:
- Artificial Intelligence
- Oncology
- Genomics
- Data Integration
- Research Platform
website: https://cybergenic.im/
---
