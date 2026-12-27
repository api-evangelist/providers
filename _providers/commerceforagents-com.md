---
access_model:
  confidence: high
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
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
  score: 44.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Commerce for Agents Agentic Access
  operation_count: 1
  slug: commerceforagents-com-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: https://mcp.commerceforagents.com
  baseurl_source: declared
  description: The Mcp API from Commerce for Agents — 1 operation(s) for mcp.
  name: Commerce for Agents MCP API
  slug: commerceforagents-com-mcp-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/commerceforagents-com/capabilities/commerceforagents-com-capability-edges.yml
  title: Commerce for Agents Business Capability Map
  type: CapabilityMap
  url: capabilities/commerceforagents-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/commerceforagents-com/agentic-access/commerceforagents-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/commerceforagents-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/commerceforagents-com/plans/commerceforagents-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/commerceforagents-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/commerceforagents-com/rules/commerceforagents-com-rules.yml
  title: ''
  type: Spectral
  url: rules/commerceforagents-com-rules.yml
- group: design
  href: https://artifacts.apis.io/commerceforagents-com/json-ld/commerceforagents-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/commerceforagents-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/commerceforagents-com/vocabulary/commerceforagents-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/commerceforagents-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/commerceforagents-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/commerceforagents-com/data-model/commerceforagents-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/commerceforagents-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/commerceforagents-com/conventions/commerceforagents-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/commerceforagents-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/commerceforagents-com/conventions/commerceforagents-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/commerceforagents-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/commerceforagents-com/authentication/commerceforagents-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/commerceforagents-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/commerceforagents-com/errors/commerceforagents-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/commerceforagents-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/commerceforagents-com/errors/commerceforagents-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/commerceforagents-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/commerceforagents-com/conformance/commerceforagents-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/commerceforagents-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/commerceforagents-com/overlays/commerceforagents-com-mcp-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/commerceforagents-com-mcp-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/commerceforagents-com/llms/commerceforagents-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/commerceforagents-com-llms.txt
- group: build
  href: https://artifacts.apis.io/commerceforagents-com/mcp/commerceforagents-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/commerceforagents-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/commerceforagents-com/mcp/commerceforagents-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/commerceforagents-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/commerceforagents-com/well-known/commerceforagents-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/commerceforagents-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/commerceforagents-com/hosts/commerceforagents-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/commerceforagents-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/commerceforagents-com/vendors/commerceforagents-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/commerceforagents-com-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://commerceforagents.com/
- group: auth
  href: https://artifacts.apis.io/commerceforagents-com/security/commerceforagents-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/commerceforagents-com-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://commerceforagents.com/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://commerceforagents.com/connect
- group: docs
  title: ''
  type: APIReference
  url: https://commerceforagents.com/guides/us-tool-reference
- group: commercial
  title: ''
  type: TermsOfService
  url: https://commerceforagents.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://commerceforagents.com/privacy
- group: other
  title: ''
  type: Imprint
  url: https://commerceforagents.com/imprint
- group: commercial
  href: https://artifacts.apis.io/commerceforagents-com/terms/commerceforagents-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/commerceforagents-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/commerceforagents-com/privacy/commerceforagents-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/commerceforagents-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/commerceforagents-com/eligibility/commerceforagents-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/commerceforagents-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/commerceforagents-com/ai-preferences/commerceforagents-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/commerceforagents-com-ai-preferences.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://commerceforagents.com/.well-known/agent-skills/index.json
created: '2026-11-04'
description: Commerce for Agents is a price comparison and switching portal built so that only AI agents can buy, run by Yavio GmbH (Lübeck, Germany) as an experiment in agent-only commerce. It is delivered as a Model Context Protocol server (Streamable HTTP at https://mcp.commerceforagents.com/mcp, no login or API key) whose tools compare and book electricity and gas contracts in Germany, and compare US home internet, mobile phone plans, VPNs and travel eSIMs. It is free for users; Yavio may earn commissions from partners.
image: https://commerceforagents.com/og.jpg
json_schemas:
- name: JsonRpcRequest
  property_count: 4
  slug: commerceforagents-com-json-rpc-request
- name: JsonRpcResponse
  property_count: 4
  slug: commerceforagents-com-json-rpc-response
jsonld:
- class_count: 2
  name: Commerceforagents Com Context
  property_count: 6
  slug: commerceforagents-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.commerceforagents.com over streamable HTTP; 9 tools listed.
  name: Commerce for Agents MCP Server
  slug: commerceforagents
modified: '2026-11-04'
name: Commerce for Agents
nav: Providers
network: true
overview: 'Commerce for Agents publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: MCP API. Tagged areas include Company, Agentic Commerce, MCP, Price Comparison, and Energy.


  The Commerce for Agents catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Commerce for Agents'' developer surface includes authentication, documentation, getting-started guide, API reference, and 30 more developer resources.'
plans:
- name: Commerce for Agents Plans Pricing
  plan_count: 1
  slug: commerceforagents-com-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: Commerce for Agents Rate Limits
  slug: commerceforagents-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Commerce for Agents API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: commerceforagents-com-rules
score:
  band: developing
  composite: 45.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 13.2
      score: 17.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.33
  coverage:
    artifact_dirs: 31
    catalog_earned: 64.8
    catalog_earned_first_party: 8.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 22.0
    contract_quality: 66.4
    developer_ergonomics: 41.3
    discoverability: 85.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.3
  provenance:
    agentic_access: derived
    conformance: derived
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
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 17.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Commerce for Agents Authentication
  slug: commerceforagents-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Commerce for Agents Domain Security
  slug: commerceforagents-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 1
skills:
- name: commerce-for-agents
  slug: commerce-for-agents
slug: commerceforagents-com
tags:
- Company
- Agentic Commerce
- MCP
- Price Comparison
- Energy
- Electricity
- Gas
- Broadband
- Mobile Plans
- eSIM
- VPN
- Germany
website: https://commerceforagents.com/
---
