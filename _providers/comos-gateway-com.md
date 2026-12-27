---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 128
  human_in_the_loop: 2
  name: comos-gateway-com Agentic Access
  operation_count: 128
  slug: comos-gateway-com-agentic-access
  summary_line: 128 operations · 128 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://mcp.comos-federation.com
  baseurl_source: declared
  description: The actions API from comos-gateway-com — 7 operation(s) for actions.
  name: comos-gateway-com Actions API
  slug: comos-gateway-com-actions-api
- baseURL: https://mcp.comos-federation.com
  baseurl_source: declared
  description: The Tools API from comos-gateway-com — 121 operation(s) for tools.
  name: comos-gateway-com Tools API
  slug: comos-gateway-com-tools-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/comos-gateway-com/capabilities/comos-gateway-com-capability-edges.yml
  title: comos-gateway-com Business Capability Map
  type: CapabilityMap
  url: capabilities/comos-gateway-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/comos-gateway-com/agentic-access/comos-gateway-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/comos-gateway-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/comos-gateway-com/rules/comos-gateway-com-rules.yml
  title: ''
  type: Spectral
  url: rules/comos-gateway-com-rules.yml
- group: design
  href: https://artifacts.apis.io/comos-gateway-com/json-ld/comos-gateway-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/comos-gateway-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/comos-gateway-com/vocabulary/comos-gateway-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/comos-gateway-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/comos-gateway-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/comos-gateway-com/data-model/comos-gateway-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/comos-gateway-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/comos-gateway-com/conformance/comos-gateway-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/comos-gateway-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/comos-gateway-com/llms/comos-gateway-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/comos-gateway-com-llms.txt
- group: other
  href: https://artifacts.apis.io/comos-gateway-com/a2a/comos-gateway-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/comos-gateway-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/comos-gateway-com/mcp/comos-gateway-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/comos-gateway-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/comos-gateway-com/well-known/comos-gateway-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/comos-gateway-com-security.txt
- group: auth
  href: https://artifacts.apis.io/comos-gateway-com/well-known/comos-gateway-com-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/comos-gateway-com-mcp-security.txt
- group: agent
  href: https://artifacts.apis.io/comos-gateway-com/well-known/comos-gateway-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/comos-gateway-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/comos-gateway-com/hosts/comos-gateway-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/comos-gateway-com-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://comos-gateway.com/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://comos-gateway.com/terms
- group: auth
  title: ''
  type: Security
  url: https://comos-gateway.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://comos-gateway.com/privacy
- group: start
  title: ''
  type: Login
  url: https://comos-gateway.com/login
- group: auth
  href: https://artifacts.apis.io/comos-gateway-com/security/comos-gateway-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/comos-gateway-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/comos-gateway-com/security/comos-gateway-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/comos-gateway-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://comos-gateway.com/
- group: docs
  title: ''
  type: Documentation
  url: https://comos-gateway.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://comos-gateway.com/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://comos-gateway.com/start
- group: operate
  title: ''
  type: Support
  url: https://comos-gateway.com/support
- group: company
  title: ''
  type: Blog
  url: https://comos-gateway.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://comos-gateway.com/pricing
- group: commercial
  href: https://artifacts.apis.io/comos-gateway-com/terms/comos-gateway-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/comos-gateway-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/comos-gateway-com/privacy/comos-gateway-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/comos-gateway-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/comos-gateway-com/eligibility/comos-gateway-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/comos-gateway-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/comos-gateway-com/ai-preferences/comos-gateway-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/comos-gateway-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/comos-gateway-com/data-license/comos-gateway-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/comos-gateway-com-data-license.yml
created: '2026-10-30'
description: ComOS is a federation of federations enabling businesses to run their own complete digital world—including catalog, customers, and agents—while participating in a broader networked economy. The platform offers customizable, on‑premise solutions that empower enterprises to own their data and integrate seamlessly with partners, delivering scalable, secure, and extensible services for modern commerce.
image: https://comos-federation.com/comos-logo.svg
json_schemas:
- name: ToolCallResult
  property_count: 5
  slug: comos-gateway-com-tool-call-result
jsonld:
- class_count: 1
  name: Comos Gateway Com Context
  property_count: 5
  slug: comos-gateway-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at comos-gateway.com requiring OAuth.
  name: comos-gateway-com MCP Server
  slug: comos-gateway-com-mcp-yml
modified: '2026-10-30'
name: comos-gateway-com
nav: Providers
network: true
overview: 'comos-gateway-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Actions API and Tools API. Tagged areas include Company, Federation, On-Premises, and Commerce.


  The comos-gateway-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  comos-gateway-com''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, and 28 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: comos-gateway-com API Rules
  rule_count: 13
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 1
  slug: comos-gateway-com-rules
score:
  band: developing
  composite: 46.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.73
      facet: regulatory
      mean: 15.1
      score: 33.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.39
  coverage:
    artifact_dirs: 37
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 52.4
    developer_ergonomics: 41.2
    discoverability: 76.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/comos-gateway-com/comos-gateway-com-2026-11-03T124946.png
security:
- kind: authentication
  name: comos-gateway-com Authentication
  slug: comos-gateway-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: comos-gateway-com Domain Security
  slug: comos-gateway-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: comos-gateway-com Vulnerability Disclosure
  slug: comos-gateway-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: catalog-search
  slug: comos-gateway-com-catalog-search
  url: https://artifacts.apis.io/comos-gateway-com/skills/comos-gateway-com-catalog-search.md
slug: comos-gateway-com
tags:
- Company
- Federation
- On-Premises
- Commerce
website: https://comos-gateway.com/
---
