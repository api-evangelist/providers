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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Streamable HTTP MCP server exposing read-only tools over Japanese public data APIs, including the e-Stat statistics tools (stats list, meta info, data catalog). Tools are selected with a comma-separat
  name: N-3 Remote MCP Server
  slug: n-3-remote-mcp-server
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/n-3-ai/conventions/n-3-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/n-3-ai-conventions.yml
- group: agent
  href: https://artifacts.apis.io/n-3-ai/llms/n-3-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/n-3-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/n-3-ai/hosts/n-3-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/n-3-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/n-3-ai/integrations/n-3-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/n-3-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/n-3-ai/vendors/n-3-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/n-3-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/n-3-ai/security/n-3-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/n-3-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://n-3.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://n-3.ai/apps/mcp-catalog
- group: start
  title: ''
  type: Portal
  url: https://n-3.ai/apps
- group: commercial
  title: ''
  type: TermsOfService
  url: https://n-3.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://n-3.ai/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/n-3inc
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://n-3.ai/privacy
created: '2026-12-24'
description: 'N-3 INC. (合同会社 N-3, Bunkyo, Tokyo) is a Japanese systems developer specializing in enterprise AI agents, MCP server construction and AI search optimization. It operates the AI Playground and a free, anonymous remote MCP server (mcp.n-3.ai) whose tools wrap Japanese public data APIs: e-Stat government statistics (listed in the MCP Registry as "e-Stat MCP"), MLIT real estate prices, National Tax Agency corporate numbers, National Diet minutes, Japan Post postal codes, public procurement and Rakuten Travel hotel search.'
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.n-3.ai; 14 tools listed.
  name: N-3 remote MCP server
  slug: n-3-ai-mcp-server
modified: '2026-12-24'
name: N-3 INC.
nav: Providers
network: true
overview: 'N-3 INC. is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, AI Agents, Government Data, and Statistics.


  N-3 INC.''s developer surface includes documentation, developer portal, and 11 more developer resources.'
plans:
- name: N-3 INC. Plans Pricing
  plan_count: 0
  slug: n-3-ai-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: N-3 INC. Rate Limits
  slug: n-3-ai-rate-limits
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.17
      facet: regulatory
      mean: 13.3
      score: 12.2
      weight: 0.15
    base: 14.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.75
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 71.7
    operational_transparency: 4.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: N-3 INC. Domain Security
  slug: n-3-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: n-3-ai
tags:
- Company
- MCP
- AI Agents
- Government Data
- Statistics
- Japan
- Real Estate
- Open Data
website: https://n-3.ai/
---
