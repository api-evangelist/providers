---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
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
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Liuwangcun Digital Assets Agentic Access
  operation_count: 11
  slug: liuwangcun-com-agentic-access
  summary_line: 11 operations · 8 acting
api_count: 1
apis:
- description: Remote streamable-HTTP MCP server listed in the official MCP Registry as com.liuwangcun.api/chinese-compliance-tools, exposing deterministic Chinese compliance checks, contract clause checklists, labo
  name: Liuwangcun Chinese Compliance Tools MCP Server
  slug: mcp-server
- description: Free public daily intelligence feed on the agent economy (x402, 402 machine payment, MCP, Agent Skills, agent commerce), generated deterministically each morning Beijing time and served as JSON and Ch
  name: Liuwangcun Kanshi Agent Economy Daily Intel
  slug: kanshi-intel
- baseURL: https://api.liuwangcun.com
  baseurl_source: declared
  description: The Guijian API from Liuwangcun Digital Assets, for guijian.
  name: Liuwangcun Digital Assets Guijian API
  slug: liuwangcun-com-guijian-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/liuwangcun-com/agentic-access/liuwangcun-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/liuwangcun-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/liuwangcun-com/plans/liuwangcun-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/liuwangcun-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/liuwangcun-com/rules/liuwangcun-com-rules.yml
  title: ''
  type: Spectral
  url: rules/liuwangcun-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/liuwangcun-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/liuwangcun-com/conventions/liuwangcun-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/liuwangcun-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/liuwangcun-com/authentication/liuwangcun-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/liuwangcun-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/liuwangcun-com/scopes/liuwangcun-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/liuwangcun-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/liuwangcun-com/errors/liuwangcun-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/liuwangcun-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/liuwangcun-com/conformance/liuwangcun-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/liuwangcun-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/liuwangcun-com/llms/liuwangcun-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/liuwangcun-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/liuwangcun-com/llms/liuwangcun-com-intel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/liuwangcun-com-intel-llms.txt
- group: other
  href: https://artifacts.apis.io/liuwangcun-com/a2a/liuwangcun-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/liuwangcun-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/liuwangcun-com/mcp/liuwangcun-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/liuwangcun-com-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/liuwangcun-com/well-known/liuwangcun-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/liuwangcun-com-security.txt
- group: agent
  href: https://artifacts.apis.io/liuwangcun-com/well-known/liuwangcun-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/liuwangcun-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/liuwangcun-com/hosts/liuwangcun-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/liuwangcun-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/liuwangcun-com/integrations/liuwangcun-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/liuwangcun-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/liuwangcun-com/vendors/liuwangcun-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/liuwangcun-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/liuwangcun-com/security/liuwangcun-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liuwangcun-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://api.liuwangcun.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.liuwangcun.com/docs/agent-economy
- group: start
  title: ''
  type: GettingStarted
  url: https://api.liuwangcun.com/mcp-setup
- group: commercial
  title: ''
  type: Pricing
  url: https://api.liuwangcun.com/pricing-note
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mingyi-blog
created: '2026-12-23'
description: 'Liuwangcun Digital Assets (刘旺存·渠成数字资产) runs an agent-economy gateway at api.liuwangcun.com that sells deterministic, rule-based Chinese-language tools to AI agents: compliance risk checks for contracts, invoices, job postings, advertising copy (China Advertising Law) and tender documents, Chinese text normalization such as RMB amount to uppercase, labor and construction calculators, and general agent utilities. Tools are exposed as a remote MCP server, a small REST surface described by OpenAPI 3.1, an A2A agent card and Agent Skills, with paid calls settled per call through HTTP 402 machine payment (Alipay A402 in CNY or x402 USDC on Base) and free tools callable anonymously.'
image: https://kinlane-productions2.s3.amazonaws.com/apis-json/apis-json-logo.jpg
layout: provider
mcp_servers:
- description: ''
  name: MCP endpoint
  slug: mcp-endpoint
modified: '2026-12-23'
name: Liuwangcun Digital Assets
nav: Providers
network: true
overview: 'Liuwangcun Digital Assets publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Guijian API, and 2 more. Tagged areas include Company, Compliance, Chinese Language, MCP, and Agentic Payments.


  The Liuwangcun Digital Assets catalog on APIs.io includes 1 Spectral governance ruleset.


  Liuwangcun Digital Assets'' developer surface includes authentication, documentation, getting-started guide, pricing, and 20 more developer resources.'
plans:
- name: Liuwangcun Digital Assets Plans Pricing
  plan_count: 75
  slug: liuwangcun-com-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Liuwangcun Digital Assets Rate Limits
  slug: liuwangcun-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: Liuwangcun Digital Assets API Rules
  rule_count: 31
  severity_counts:
    error: 27
    hint: 0
    info: 2
    warn: 2
  slug: liuwangcun-com-rules
scopes:
- name: Liuwangcun Digital Assets Scopes
  scope_count: 3
  slug: liuwangcun-com-scopes
  summary_line: 3 scopes
score:
  band: developing
  composite: 40.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 19.5
      score: 22.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.37
  coverage:
    artifact_dirs: 22
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 53.3
    developer_ergonomics: 39.5
    discoverability: 85.0
    operational_transparency: 14.3
  provenance:
    agentic_access: derived
    conformance: derived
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
    regime: Payments
    regime_id: payments
    score: 22.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Liuwangcun Digital Assets Authentication
  slug: liuwangcun-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Liuwangcun Digital Assets Domain Security
  slug: liuwangcun-com-domain-security
  summary_line: TLSv1.3
skill_count: 5
skills:
- name: check-ad-copy-compliance
  slug: liuwangcun-com-check-ad-copy-compliance
  url: https://artifacts.apis.io/liuwangcun-com/skills/liuwangcun-com-check-ad-copy-compliance.md
- name: issue-agent-action-receipt
  slug: liuwangcun-com-issue-agent-action-receipt
  url: https://artifacts.apis.io/liuwangcun-com/skills/liuwangcun-com-issue-agent-action-receipt.md
- name: polish-chinese-financial-text
  slug: liuwangcun-com-polish-chinese-financial-text
  url: https://artifacts.apis.io/liuwangcun-com/skills/liuwangcun-com-polish-chinese-financial-text.md
- name: review-chinese-contract-risk
  slug: liuwangcun-com-review-chinese-contract-risk
  url: https://artifacts.apis.io/liuwangcun-com/skills/liuwangcun-com-review-chinese-contract-risk.md
- name: screen-tender-documents
  slug: liuwangcun-com-screen-tender-documents
  url: https://artifacts.apis.io/liuwangcun-com/skills/liuwangcun-com-screen-tender-documents.md
slug: liuwangcun-com
tags:
- Company
- Compliance
- Chinese Language
- MCP
- Agentic Payments
- x402
- Contract Analysis
- Text Processing
- AI Agents
website: https://api.liuwangcun.com/
---
