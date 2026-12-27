---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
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
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 128
  human_in_the_loop: 2
  name: ComOS Agentic Access
  operation_count: 128
  slug: comos-portal-com-agentic-access
  summary_line: 128 operations · 128 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://mcp.comos-federation.com
  baseurl_source: declared
  description: The ComOS commerce network gateway, fronting every merchant tenant. Each operation is a federation tool exposed as POST /tools/{tool_name}; pass tenant_id to scope a call to a merchant. The provider s
  name: ComOS Federation Gateway
  slug: comos-federation-gateway
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/comos-portal-com/agentic-access/comos-portal-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/comos-portal-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/comos-portal-com/plans/comos-portal-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/comos-portal-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/comos-portal-com/rules/comos-portal-com-rules.yml
  title: ''
  type: Spectral
  url: rules/comos-portal-com-rules.yml
- group: design
  href: https://artifacts.apis.io/comos-portal-com/json-ld/comos-portal-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/comos-portal-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/comos-portal-com/vocabulary/comos-portal-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/comos-portal-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/comos-portal-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/comos-portal-com/data-model/comos-portal-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/comos-portal-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/comos-portal-com/changelog/comos-portal-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/comos-portal-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/comos-portal-com/conventions/comos-portal-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/comos-portal-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/comos-portal-com/conventions/comos-portal-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/comos-portal-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/comos-portal-com/authentication/comos-portal-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/comos-portal-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/comos-portal-com/scopes/comos-portal-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/comos-portal-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/comos-portal-com/lifecycle/comos-portal-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/comos-portal-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/comos-portal-com/conformance/comos-portal-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/comos-portal-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/comos-portal-com/overlays/comos-portal-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/comos-portal-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/comos-portal-com/llms/comos-portal-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/comos-portal-com-llms.txt
- group: other
  href: https://artifacts.apis.io/comos-portal-com/a2a/comos-portal-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/comos-portal-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/comos-portal-com/mcp/comos-portal-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/comos-portal-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/comos-portal-com/mcp/comos-portal-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/comos-portal-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/comos-portal-com/well-known/comos-portal-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/comos-portal-com-security.txt
- group: auth
  href: https://artifacts.apis.io/comos-portal-com/well-known/comos-portal-com-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/comos-portal-com-mcp-security.txt
- group: agent
  href: https://artifacts.apis.io/comos-portal-com/well-known/comos-portal-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/comos-portal-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/comos-portal-com/hosts/comos-portal-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/comos-portal-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/comos-portal-com/integrations/comos-portal-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/comos-portal-com-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/comos-portal-com/packages/comos-portal-com-packages.yml
  title: ''
  type: SDKs
  url: packages/comos-portal-com-packages.yml
- group: build
  href: https://artifacts.apis.io/comos-portal-com/packages/comos-portal-com-packages.yml
  title: ''
  type: Packages
  url: packages/comos-portal-com-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://comos-portal.com/support
- group: start
  title: ''
  type: Login
  url: https://comos-portal.com/login
- group: auth
  href: https://artifacts.apis.io/comos-portal-com/security/comos-portal-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/comos-portal-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/comos-portal-com/security/comos-portal-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/comos-portal-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://comos-portal.com/
- group: docs
  title: ''
  type: Documentation
  url: https://comos-portal.com/docs
- group: company
  title: ''
  type: Blog
  url: https://comos-portal.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://comos-portal.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://comos-portal.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://comos-portal.com/privacy
- group: auth
  title: ''
  type: TrustCenter
  url: https://comos-portal.com/trust
- group: auth
  title: ''
  type: Security
  url: https://comos-portal.com/security
- group: agent
  title: ''
  type: LLMsTxt
  url: https://comos-portal.com/llms.txt
created: '2026-11-04'
description: 'ComOS is an AI-native operating system for commerce run by ComOS Federation, Inc. (a Delaware corporation). It describes itself as a federation of federations: every business on it runs a complete world of its own (catalog, customers and agents) while the network holds one economy with one mint, one ledger and one settlement rail. Businesses can install a ComOS node on a machine they own or start free in the ComOS cloud, paying only when money moves. The site publishes machine-readable surfaces for agents, including /llms.txt, /.well-known/comos-vendor.json and /openapi.json. The canonical brand site is comos-federation.com; comos-portal.com serves the same ComOS pages.'
image: https://comos-portal.com/comos-logo.svg
json_schemas:
- name: ToolCallResult
  property_count: 5
  slug: comos-portal-com-tool-call-result
jsonld:
- class_count: 1
  name: Comos Portal Com Context
  property_count: 5
  slug: comos-portal-com-context
layout: provider
mcp_servers:
- description: Official hosted MCP server for the ComOS commerce network. One federated, stateless Streamable HTTP endpoint fronts every merchant tenant; pass tenant_id to scope a call. initialize returned serverInf
  name: ComOS Federation Gateway MCP Server
  slug: comos-federation-gateway-mcp-server
modified: '2026-11-04'
name: ComOS
nav: Providers
network: true
overview: 'ComOS publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Federation Gateway. Tagged areas include Company, Commerce, AI Agents, Operating System, and Federation.


  The ComOS catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ComOS''s developer surface includes changelog, authentication, support, documentation, engineering blog, pricing, and 33 more developer resources.'
plans:
- name: ComOS Plans Pricing
  plan_count: 1
  slug: comos-portal-com-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: ComOS Rate Limits
  slug: comos-portal-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: ComOS API Rules
  rule_count: 39
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 2
  slug: comos-portal-com-rules
scopes:
- name: ComOS Scopes
  scope_count: 72
  slug: comos-portal-com-scopes
  summary_line: 72 scopes
score:
  band: developing
  composite: 52.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.23
      facet: regulatory
      mean: 19.5
      score: 41.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.39
  coverage:
    artifact_dirs: 31
    catalog_earned: 61.2
    catalog_earned_first_party: 8.0
    catalog_gap: 53.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 35.6
    contract_quality: 49.7
    developer_ergonomics: 48.3
    discoverability: 85.0
    operational_transparency: 23.8
  previous_composite: 52.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 41.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ComOS Authentication
  slug: comos-portal-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: ComOS Domain Security
  slug: comos-portal-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: ComOS Vulnerability Disclosure
  slug: comos-portal-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: become-a-vendor
  slug: comos-portal-com-become-a-vendor
  url: https://artifacts.apis.io/comos-portal-com/skills/comos-portal-com-become-a-vendor.md
- name: shop-the-network
  slug: comos-portal-com-shop-the-network
  url: https://artifacts.apis.io/comos-portal-com/skills/comos-portal-com-shop-the-network.md
- name: verify-the-network
  slug: comos-portal-com-verify-the-network
  url: https://artifacts.apis.io/comos-portal-com/skills/comos-portal-com-verify-the-network.md
slug: comos-portal-com
tags:
- Company
- Commerce
- AI Agents
- Operating System
- Federation
- Payments
- Ledger
- Self-Hosted
- E-Commerce
- MCP
website: https://comos-portal.com/
---
