---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Novaeon Studio Agentic Access
  operation_count: 7
  slug: novaeon-studio-agentic-access
  summary_line: 7 operations · 4 acting
api_count: 1
apis:
- description: 'Remote Streamable HTTP MCP server, no authentication: read the site as markdown, find the matching service, list free call slots, book the Agent Strategy Call and send an inquiry on behalf of a person'
  name: Novaeon Studio MCP Server
  slug: novaeon-studio-mcp-server
- description: 'A2A agent (JSON-RPC binding) acting as the studio front desk: answers questions about Novaeon, returns site pages as markdown and forwards inquiries.'
  name: Novaeon Studio A2A Agent
  slug: novaeon-studio-a2a-agent
- baseURL: https://novaeon.studio
  baseurl_source: declared
  description: The A2a API from Novaeon Studio, for a2a.
  name: Novaeon Studio A2a API
  slug: novaeon-studio-a2a-api
- baseURL: https://novaeon.studio
  baseurl_source: declared
  description: The Booking API from Novaeon Studio, for booking.
  name: Novaeon Studio Booking API
  slug: novaeon-studio-booking-api
- baseURL: https://novaeon.studio
  baseurl_source: declared
  description: The Lead API from Novaeon Studio, for lead.
  name: Novaeon Studio Lead API
  slug: novaeon-studio-lead-api
- baseURL: https://novaeon.studio
  baseurl_source: declared
  description: The Mcp API from Novaeon Studio, for mcp.
  name: Novaeon Studio MCP API
  slug: novaeon-studio-mcp-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/novaeon-studio/agentic-access/novaeon-studio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/novaeon-studio-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/novaeon-studio/rate-limits/novaeon-studio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/novaeon-studio-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/novaeon-studio/rules/novaeon-studio-rules.yml
  title: ''
  type: Spectral
  url: rules/novaeon-studio-rules.yml
- group: design
  href: https://artifacts.apis.io/novaeon-studio/conventions/novaeon-studio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/novaeon-studio-conventions.yml
- group: auth
  href: https://artifacts.apis.io/novaeon-studio/security/novaeon-studio-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/novaeon-studio-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/novaeon-studio/errors/novaeon-studio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/novaeon-studio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/novaeon-studio/conformance/novaeon-studio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/novaeon-studio-conformance.yml
- group: agent
  href: https://artifacts.apis.io/novaeon-studio/llms/novaeon-studio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/novaeon-studio-llms.txt
- group: other
  href: https://artifacts.apis.io/novaeon-studio/a2a/novaeon-studio-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/novaeon-studio-a2a.yml
- group: build
  href: https://artifacts.apis.io/novaeon-studio/mcp/novaeon-studio-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/novaeon-studio-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/novaeon-studio/mcp/novaeon-studio-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/novaeon-studio-mcp.yml
- group: auth
  href: https://artifacts.apis.io/novaeon-studio/well-known/novaeon-studio-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/novaeon-studio-security.txt
- group: agent
  href: https://artifacts.apis.io/novaeon-studio/well-known/novaeon-studio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/novaeon-studio-well-known.yml
- group: other
  href: https://artifacts.apis.io/novaeon-studio/hosts/novaeon-studio-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/novaeon-studio-hosts.yml
- group: other
  href: https://artifacts.apis.io/novaeon-studio/vendors/novaeon-studio-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/novaeon-studio-vendors.yml
- group: auth
  href: https://artifacts.apis.io/novaeon-studio/security/novaeon-studio-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/novaeon-studio-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/novaeon-studio/security/novaeon-studio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/novaeon-studio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://novaeon.studio/
- group: company
  title: ''
  type: Blog
  url: https://novaeon.studio/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NovaeonStudio
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://novaeon.studio/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://novaeon.studio/terms
- group: operate
  title: ''
  type: Support
  url: https://novaeon.studio/contact/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/novaeonstudio
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://novaeon.studio/privacy
- group: other
  title: ''
  type: AITransparency
  url: https://novaeon.studio/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://novaeon.studio/privacy
created: '2026-12-23'
description: 'Novaeon Studio (operated by NOVAEON STUDIO S.R.L., Romania) is a vendor-neutral AI agent consulting and engineering studio, branded "The AI Agent Factory": it designs, builds, connects (MCP and A2A), releases and runs AI agents on Microsoft, Google, AWS, Salesforce, ServiceNow, Oracle, Workday, SAP and private models, alongside custom software, AI release management, SAP governance and security testing. Its own agent-facing surface is a public anonymous MCP server, an A2A agent and small booking and contact endpoints described by an OpenAPI, plus llms.txt, an RFC 9727 api-catalog and published agent skills.'
image: https://novaeon.studio/og/og-en.png
layout: provider
mcp_servers:
- description: Remote MCP server at novaeon.studio; 7 tools listed.
  name: Novaeon Studio MCP server
  slug: novaeon-studio-mcp-server
modified: '2026-12-23'
name: Novaeon Studio
nav: Providers
network: true
overview: 'Novaeon Studio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including A2a API, Booking API, Lead API, and 3 more. Tagged areas include Company, AI Agents, Consulting, MCP, and A2A.


  The Novaeon Studio catalog on APIs.io includes 1 Spectral governance ruleset.


  Novaeon Studio''s developer surface includes engineering blog, support, and 25 more developer resources.'
plans:
- name: Novaeon Studio Plans Pricing
  plan_count: 0
  slug: novaeon-studio-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 2
  name: Novaeon Studio Rate Limits
  slug: novaeon-studio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: Novaeon Studio API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: novaeon-studio-rules
score:
  band: thin
  composite: 35.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.99
      facet: regulatory
      mean: 15.1
      score: 35.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.79
  coverage:
    artifact_dirs: 19
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 54.8
    developer_ergonomics: 7.0
    discoverability: 85.0
    operational_transparency: 33.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Novaeon Studio Domain Security
  slug: novaeon-studio-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Novaeon Studio Vulnerability Disclosure
  slug: novaeon-studio-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: novaeon-contact
  slug: novaeon-contact
  url: https://artifacts.apis.io/novaeon-studio/skills/novaeon-contact.md
- name: novaeon-studio-info
  slug: novaeon-studio-info
  url: https://artifacts.apis.io/novaeon-studio/skills/novaeon-studio-info.md
slug: novaeon-studio
tags:
- Company
- AI Agents
- Consulting
- MCP
- A2A
- SAP
- Software Development
- Romania
website: https://novaeon.studio/
---
