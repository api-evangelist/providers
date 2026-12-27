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
  score: 3.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://wizbi.ai/trust
- group: agent
  href: https://artifacts.apis.io/wizbi-ai/llms/wizbi-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wizbi-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/wizbi-ai/mcp/wizbi-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/wizbi-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/wizbi-ai/well-known/wizbi-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wizbi-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/wizbi-ai/well-known/wizbi-ai-legal-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wizbi-ai-legal-security.txt
- group: auth
  href: https://artifacts.apis.io/wizbi-ai/well-known/wizbi-ai-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wizbi-ai-app-security.txt
- group: auth
  href: https://artifacts.apis.io/wizbi-ai/well-known/wizbi-ai-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wizbi-ai-api-security.txt
- group: agent
  href: https://artifacts.apis.io/wizbi-ai/well-known/wizbi-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wizbi-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/wizbi-ai/hosts/wizbi-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wizbi-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/wizbi-ai/vendors/wizbi-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wizbi-ai-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://legal.wizbi.ai/support
- group: auth
  title: ''
  type: Security
  url: https://wizbi.ai/security
- group: other
  title: ''
  type: Leadership
  url: https://wizbi.ai/management
- group: auth
  href: https://artifacts.apis.io/wizbi-ai/security/wizbi-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/wizbi-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/wizbi-ai/security/wizbi-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wizbi-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wizbi-ai/security/wizbi-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wizbi-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wizbi.ai/
coverage:
  checked: '2026-11-28'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found at the API host (https://api.wizbi.ai/openapi.json returned 404).
  evidence:
  - status: 404
    url: https://api.wizbi.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: WizBI provides an AI-powered intelligence layer that connects to a company’s data sources and delivers real‑time answers via chat platforms, email, and AI agents. The platform integrates with databases, ERP systems, spreadsheets, and cloud services, offering 24/7 AI workers that can answer queries, generate reports, and trigger alerts. It emphasizes security with ISO/IEC 27001 certification, data isolation, encryption, and a responsible disclosure policy. WizBI serves businesses across various sectors, enabling seamless data access and automation through popular channels like WhatsApp, Teams, Slack, and more.
image: https://wizbi.ai/og3-home.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at wizbi.ai.
  name: WizBI MCP Server
  slug: wizbi-ai-mcp-yml
modified: '2026-11-28'
name: WizBI
nav: Providers
network: true
overview: 'WizBI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Data Integration, Automation, Security, and Business Intelligence.


  WizBI''s developer surface includes support and 16 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.56
      facet: regulatory
      mean: 15.1
      score: 18.8
      weight: 0.15
    base: 11.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.29
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 70.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: WizBI Domain Security
  slug: wizbi-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: WizBI Vulnerability Disclosure
  slug: wizbi-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: WizBI Trust Center
  slug: wizbi-ai-trust-center
  summary_line: ISO 27001
slug: wizbi-ai
tags:
- Artificial Intelligence
- Data Integration
- Automation
- Security
- Business Intelligence
website: https://wizbi.ai/
---
