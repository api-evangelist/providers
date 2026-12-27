---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
    agent_card: flavored
    agent_skills: partial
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
    idempotency: false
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
  score: 48.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 128
  human_in_the_loop: 2
  name: ComOS Agentic Access
  operation_count: 128
  slug: comos-federation-com-agentic-access
  summary_line: 128 operations · 128 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://mcp.comos-federation.com
  baseurl_source: declared
  description: The ComOS commerce network gateway fronting every merchant tenant; each operation is a federation tool (catalog, shopping, federation governance, ledger and more) invoked as POST /tools/{tool}, scoped
  name: ComOS Federation Gateway
  slug: comos-federation-gateway
artifact_total: 17
common:
- group: build
  href: https://artifacts.apis.io/comos-federation-com/integrations/comos-federation-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/comos-federation-com-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/comos-federation-com/agentic-access/comos-federation-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/comos-federation-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/comos-federation-com/plans/comos-federation-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/comos-federation-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/comos-federation-com/rules/comos-federation-com-rules.yml
  title: ''
  type: Spectral
  url: rules/comos-federation-com-rules.yml
- group: design
  href: https://artifacts.apis.io/comos-federation-com/json-ld/comos-federation-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/comos-federation-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/comos-federation-com/vocabulary/comos-federation-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/comos-federation-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/comos-federation-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/comos-federation-com/data-model/comos-federation-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/comos-federation-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/comos-federation-com/changelog/comos-federation-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/comos-federation-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/comos-federation-com/conventions/comos-federation-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/comos-federation-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/comos-federation-com/authentication/comos-federation-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/comos-federation-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/comos-federation-com/scopes/comos-federation-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/comos-federation-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/comos-federation-com/lifecycle/comos-federation-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/comos-federation-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/comos-federation-com/conformance/comos-federation-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/comos-federation-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/comos-federation-com/overlays/comos-federation-com-gateway-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/comos-federation-com-gateway-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/comos-federation-com/llms/comos-federation-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/comos-federation-com-llms.txt
- group: other
  href: https://artifacts.apis.io/comos-federation-com/a2a/comos-federation-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/comos-federation-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/comos-federation-com/mcp/comos-federation-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/comos-federation-com-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/comos-federation-com/well-known/comos-federation-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/comos-federation-com-security.txt
- group: auth
  href: https://artifacts.apis.io/comos-federation-com/well-known/comos-federation-com-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/comos-federation-com-mcp-security.txt
- group: auth
  href: https://artifacts.apis.io/comos-federation-com/well-known/comos-federation-com-earth-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/comos-federation-com-earth-security.txt
- group: agent
  href: https://artifacts.apis.io/comos-federation-com/well-known/comos-federation-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/comos-federation-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/comos-federation-com/hosts/comos-federation-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/comos-federation-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/comos-federation-com/packages/comos-federation-com-packages.yml
  title: ''
  type: SDKs
  url: packages/comos-federation-com-packages.yml
- group: build
  href: https://artifacts.apis.io/comos-federation-com/packages/comos-federation-com-packages.yml
  title: ''
  type: Packages
  url: packages/comos-federation-com-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ComOS-Federation
- group: auth
  href: https://artifacts.apis.io/comos-federation-com/security/comos-federation-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/comos-federation-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/comos-federation-com/security/comos-federation-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/comos-federation-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://comos-federation.com/
- group: docs
  title: ''
  type: Documentation
  url: https://comos-federation.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://comos-federation.com/get-started
- group: company
  title: ''
  type: Blog
  url: https://comos-federation.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://comos-federation.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://comos-federation.com/support
- group: start
  title: ''
  type: Login
  url: https://comos-federation.com/login
- group: start
  title: ''
  type: SignUp
  url: https://comos-federation.com/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://comos-federation.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://comos-federation.com/privacy
- group: auth
  title: ''
  type: Security
  url: https://comos-federation.com/security
- group: auth
  title: ''
  type: TrustCenter
  url: https://comos-federation.com/trust
- group: agent
  title: ''
  type: LLMsTxt
  url: https://comos-federation.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/comos-federation-com/terms/comos-federation-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/comos-federation-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/comos-federation-com/privacy/comos-federation-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/comos-federation-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/comos-federation-com/eligibility/comos-federation-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/comos-federation-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/comos-federation-com/ai-preferences/comos-federation-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/comos-federation-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/comos-federation-com/data-license/comos-federation-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/comos-federation-com-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/comos-federation/initiate-change
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/comos-federation/proof-before-done
created: '2026-11-04'
description: 'ComOS is an AI-native operating system for commerce run by ComOS Federation Inc., built as a ''federation of federations'': every business that joins runs a world of its own (catalog, customers, agents), composing platforms such as retail, bookings, services, rentals, digital goods, shipping and messaging, while the network holds a single economy with one mint, one ledger and one settlement rail. Businesses can install a node on their own machine or start free in the ComOS cloud, and AI agents reach every merchant on the network through one federated MCP endpoint. The site publishes machine-readable surfaces including llms.txt, an OpenAPI document and a vendor well-known file.'
image: https://comos-federation.com/comos-logo.svg
json_schemas:
- name: ToolCallResult
  property_count: 5
  slug: comos-federation-com-tool-call-result
jsonld:
- class_count: 1
  name: Comos Federation Com Context
  property_count: 5
  slug: comos-federation-com-context
layout: provider
mcp_servers:
- description: ''
  name: ComOS MCP Server
  slug: mcp
- description: ''
  name: ComOS MCP Server
  slug: mcp-2
- description: ''
  name: ComOS MCP Server
  slug: mcp-3
modified: '2026-11-04'
name: ComOS
nav: Providers
network: true
overview: 'ComOS publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Federation Gateway. Tagged areas include Company, Commerce, AI Agents, MCP, and Federation.


  The ComOS catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ComOS''s developer surface includes changelog, authentication, documentation, getting-started guide, engineering blog, pricing, support, and 41 more developer resources.'
plans:
- name: ComOS Plans Pricing
  plan_count: 1
  slug: comos-federation-com-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: ComOS Rate Limits
  slug: comos-federation-com-rate-limits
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
  slug: comos-federation-com-rules
scopes:
- name: ComOS Scopes
  scope_count: 72
  slug: comos-federation-com-scopes
  summary_line: 72 scopes
score:
  band: strong
  composite: 56.0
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
    base: 53.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.99
  coverage:
    artifact_dirs: 36
    catalog_earned: 61.2
    catalog_earned_first_party: 8.0
    catalog_gap: 53.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 49.7
    developer_ergonomics: 48.3
    discoverability: 85.0
    operational_transparency: 28.6
  previous_composite: 56.0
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
  slug: comos-federation-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ComOS Domain Security
  slug: comos-federation-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: ComOS Vulnerability Disclosure
  slug: comos-federation-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: become-a-vendor
  slug: comos-federation-com-become-a-vendor
  url: https://artifacts.apis.io/comos-federation-com/skills/comos-federation-com-become-a-vendor.md
- name: orient-on-federation
  slug: comos-federation-com-orient-on-federation
  url: https://artifacts.apis.io/comos-federation-com/skills/comos-federation-com-orient-on-federation.md
- name: shop-the-network
  slug: comos-federation-com-shop-the-network
  url: https://artifacts.apis.io/comos-federation-com/skills/comos-federation-com-shop-the-network.md
slug: comos-federation-com
tags:
- Company
- Commerce
- AI Agents
- MCP
- Federation
- Payments
- Self-Hosted
- Operating System
website: https://comos-federation.com/
---
