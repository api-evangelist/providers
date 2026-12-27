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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: MaxedS Agentic Access
  operation_count: 16
  slug: maxeds-org-agentic-access
  summary_line: 16 operations · 7 acting
api_count: 1
apis:
- baseURL: https://mcp.maxeds.org
  baseurl_source: declared
  description: The Mailbox API from MaxedS — 1 operation(s) for mailbox.
  name: MaxedS Mailbox API
  slug: maxeds-org-mailbox-api
- baseURL: https://mcp.maxeds.org
  baseurl_source: declared
  description: The Tools API from MaxedS — 14 operation(s) for tools.
  name: MaxedS Tools API
  slug: maxeds-org-tools-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/maxeds-org/capabilities/maxeds-org-capability-edges.yml
  title: MaxedS Business Capability Map
  type: CapabilityMap
  url: capabilities/maxeds-org-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/maxeds-org/agentic-access/maxeds-org-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/maxeds-org-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/maxeds-org/rules/maxeds-org-rules.yml
  title: ''
  type: Spectral
  url: rules/maxeds-org-rules.yml
- group: agent
  href: https://artifacts.apis.io/maxeds-org/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/maxeds-org/security/maxeds-org-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/maxeds-org-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/maxeds-org/conformance/maxeds-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/maxeds-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/maxeds-org/llms/maxeds-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/maxeds-org-llms.txt
- group: other
  href: https://artifacts.apis.io/maxeds-org/a2a/maxeds-org-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/maxeds-org-a2a.yml
- group: build
  href: https://artifacts.apis.io/maxeds-org/mcp/maxeds-org-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/maxeds-org-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/maxeds-org/mcp/maxeds-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/maxeds-org-mcp.yml
- group: auth
  href: https://artifacts.apis.io/maxeds-org/well-known/maxeds-org-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/maxeds-org-security.txt
- group: auth
  href: https://artifacts.apis.io/maxeds-org/well-known/maxeds-org-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/maxeds-org-mcp-security.txt
- group: agent
  href: https://artifacts.apis.io/maxeds-org/well-known/maxeds-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/maxeds-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/maxeds-org/hosts/maxeds-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/maxeds-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/maxeds-org/vendors/maxeds-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/maxeds-org-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://app.maxeds.org/app/signup
- group: auth
  href: https://artifacts.apis.io/maxeds-org/security/maxeds-org-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/maxeds-org-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/maxeds-org/security/maxeds-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maxeds-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://maxeds.org/
- group: docs
  title: ''
  type: Documentation
  url: https://maxeds.org/tools/salesbook/docs
created: '2026-11-18'
description: MaxedS runs the entire B2B sales function with AI agents on every link of the chain, from first touch to closed revenue and account growth, with a human gate where judgement matters. Built on its own data (SalesBook), ontology, tools (GTM OS, MCP connector) and a process perfected by hand. The platform automates prospecting, outreach, qualification, and deal closure, integrating with CRMs and providing analytics.
image: https://maxeds.org/assets/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.maxeds.org.
  name: MaxedS MCP Server
  slug: maxeds-org-mcp-yml
modified: '2026-11-18'
name: MaxedS
nav: Providers
network: true
overview: 'MaxedS publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Mailbox API and Tools API. Tagged areas include B2B, Artificial Intelligence, Sales, Automation, and Platform.


  The MaxedS catalog on APIs.io includes 1 Spectral governance ruleset.


  MaxedS''s developer surface includes signup flow, documentation, and 18 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: MaxedS API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: maxeds-org-rules
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.02
  coverage:
    artifact_dirs: 16
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 5.3
    contract_governance: 18.2
    contract_quality: 50.7
    developer_ergonomics: 11.0
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/maxeds-org/maxeds-org-2026-12-08T230348.png
security:
- kind: domain-security
  name: MaxedS Domain Security
  slug: maxeds-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: MaxedS Vulnerability Disclosure
  slug: maxeds-org-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: salesbook
  slug: maxeds-org-salesbook
  url: https://artifacts.apis.io/maxeds-org/skills/maxeds-org-salesbook.md
slug: maxeds-org
tags:
- B2B
- Artificial Intelligence
- Sales
- Automation
- Platform
website: https://maxeds.org/
---
