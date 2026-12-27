---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 59.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Due Diligence MCP Agentic Access
  operation_count: 32
  slug: duediligencemcp-com-agentic-access
  summary_line: 32 operations · 16 acting
api_count: 1
apis:
- baseURL: https://duediligencemcp.com
  baseurl_source: declared
  description: 'REST API for checking companies: register search and records, sanctions screening, beneficial owners, SEC filings and filing text, private fundraising notices, listed company profiles, and US federal '
  name: Due Diligence MCP API
  slug: duediligencemcp-com-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/duediligencemcp-com/agentic-access/duediligencemcp-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/duediligencemcp-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/duediligencemcp-com/rules/duediligencemcp-com-rules.yml
  title: ''
  type: Spectral
  url: rules/duediligencemcp-com-rules.yml
- group: design
  href: https://artifacts.apis.io/duediligencemcp-com/json-ld/duediligencemcp-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/duediligencemcp-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/duediligencemcp-com/vocabulary/duediligencemcp-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/duediligencemcp-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/duediligencemcp-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/duediligencemcp-com/data-model/duediligencemcp-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/duediligencemcp-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/duediligencemcp-com/conventions/duediligencemcp-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/duediligencemcp-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/duediligencemcp-com/lifecycle/duediligencemcp-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/duediligencemcp-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/duediligencemcp-com/errors/duediligencemcp-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/duediligencemcp-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/duediligencemcp-com/conformance/duediligencemcp-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/duediligencemcp-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/duediligencemcp-com/overlays/duediligencemcp-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/duediligencemcp-com-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/duediligencemcp-com/integrations/duediligencemcp-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/duediligencemcp-com-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/duediligencemcp-com/plans/duediligencemcp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/duediligencemcp-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/duediligencemcp-com/security/duediligencemcp-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/duediligencemcp-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/duediligencemcp-com/authentication/duediligencemcp-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/duediligencemcp-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/duediligencemcp-com/llms/duediligencemcp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/duediligencemcp-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/duediligencemcp-com/mcp/duediligencemcp-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/duediligencemcp-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/duediligencemcp-com/well-known/duediligencemcp-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/duediligencemcp-com-security.txt
- group: auth
  href: https://artifacts.apis.io/duediligencemcp-com/well-known/duediligencemcp-com-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/duediligencemcp-com-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/duediligencemcp-com/well-known/duediligencemcp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/duediligencemcp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/duediligencemcp-com/hosts/duediligencemcp-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/duediligencemcp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/duediligencemcp-com/vendors/duediligencemcp-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/duediligencemcp-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://duediligencemcp.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://duediligencemcp.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://duediligencemcp.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://duediligencemcp.com/pricing
- group: start
  title: ''
  type: Login
  url: https://duediligencemcp.com/login
- group: company
  title: ''
  type: Blog
  url: https://duediligencemcp.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://duediligencemcp.com/connect
- group: auth
  href: https://artifacts.apis.io/duediligencemcp-com/security/duediligencemcp-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/duediligencemcp-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/duediligencemcp-com/security/duediligencemcp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/duediligencemcp-com-domain-security.yml
- group: company
  href: https://duediligencemcp.com/
  title: ''
  type: Website
  url: https://duediligencemcp.com/?ref=apisio
- group: docs
  title: ''
  type: Documentation
  url: https://duediligencemcp.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://duediligencemcp.com/tools
- group: start
  title: ''
  type: SignUp
  url: https://duediligencemcp.com/login
- group: operate
  title: ''
  type: Support
  url: https://duediligencemcp.com/support
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://duediligencemcp.com/privacy
created: '2026-12-16'
description: Due Diligence MCP lets AI agents and developers check companies through one REST API and a hosted MCP server. It returns company register records with officers and owners, screens names against the US and UK sanctions lists, finds holders of more than 5 percent, and searches SEC filings and their full text. It also covers listed company profiles and US federal contracts and spending. Calls use an API key and are priced in credits, with a free monthly plan. The service is operated by Universal Data Labs LLC.
image: https://duediligencemcp.com/icon.png
jsonld:
- class_count: 1
  name: Duediligencemcp Com Context
  property_count: 6
  slug: duediligencemcp-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at duediligencemcp.com requiring OAuth; 15 tools listed.
  name: Due Diligence MCP
  slug: com-duediligencemcp-mcp
modified: '2026-12-25'
name: Due Diligence MCP
nav: Providers
network: true
overview: 'Due Diligence MCP publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Due Diligence, Compliance, KYC, and AI Agents.


  The Due Diligence MCP catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Due Diligence MCP''s developer surface includes authentication, pricing, engineering blog, getting-started guide, documentation, API reference, signup flow, and 30 more developer resources.'
plans:
- name: Due Diligence MCP Plans Pricing
  plan_count: 5
  slug: duediligencemcp-com-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: Due Diligence MCP Rate Limits
  slug: duediligencemcp-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Due Diligence MCP API Rules
  rule_count: 65
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 1
  slug: duediligencemcp-com-rules
score:
  band: strong
  composite: 58.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.94
      facet: regulatory
      mean: 20.6
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.54
  coverage:
    artifact_dirs: 26
    catalog_earned: 59.8
    catalog_earned_first_party: 12.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 27.3
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 69.6
    developer_ergonomics: 53.5
    discoverability: 85.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Due Diligence MCP Authentication
  slug: duediligencemcp-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Due Diligence MCP Domain Security
  slug: duediligencemcp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Due Diligence MCP Vulnerability Disclosure
  slug: duediligencemcp-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: duediligencemcp-com
tags:
- Company
- Due Diligence
- Compliance
- KYC
- AI Agents
- Sanctions Screening
- Company Registry
- SEC Filings
- Government Contracts
- MCP
website: https://duediligencemcp.com/
---
