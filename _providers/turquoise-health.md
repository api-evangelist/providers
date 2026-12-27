---
access_model:
  confidence: high
  label: Free demo account, sales-gated production
  onboarding: self-serve
  pricing: unknown
  public: true
  source:
  - https://turquoise.health/signup/?signupContext=api
  - https://turquoise.health/api/docs/start-building.md
  trial: true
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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Turquoise Health Agentic Access
  operation_count: 15
  slug: turquoise-health-agentic-access
  summary_line: 15 operations · 1 acting
api_count: 1
apis:
- description: Hosted Model Context Protocol server exposing Turquoise's consumer pricing to AI agents over streamable HTTP. Five workflow-shaped tools — find_entity, compare_prices, provider_cost_detail, explain_pr
  name: Turquoise Connector (MCP)
  slug: turquoise-connector-mcp
- description: Turquoise's open library of Standard Service Packages, which gather all medical services, materials and fees associated with a healthcare procedure and represent them as a single standardized code. SS
  name: Standard Service Packages (SSP)
  slug: standard-service-packages-ssp
- baseURL: https://api.turquoise.health
  baseurl_source: declared
  description: The Consumer Pricing API from Turquoise Health — 15 operation(s) for consumer pricing.
  name: Turquoise Health Consumer Pricing API
  phrasing_intents:
  - id: v3_get_provider_types
    intent: List provider types for pricing
    question: What provider types can I filter pricing providers by?
  - id: v3_list_providers
    intent: Find providers with pricing
    question: Which providers have a price estimate for a given package and payer?
  - id: v3_get_provider
    intent: Get a provider's details
    question: What are the details of a single provider?
  - id: v3_list_payers
    intent: List payers with pricing
    question: Which payers have price estimates for a given package?
  - id: v3_get_payer
    intent: Get a payer's details
    question: What are the details of a single payer?
  - id: v3_list_networks
    intent: List payer networks with pricing
    question: Which payer networks have price estimates for a given package?
  - id: v3_get_network
    intent: Look up a payer network
    question: What are the details of a payer network?
  - id: v3_list_packages
    intent: Find service packages priced for a provider
    question: Which service packages does Turquoise have price estimates for at a provider?
  phrasing_ops: 15
  slug: turquoise-health-consumer-pricing-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/turquoise-health/capabilities/turquoise-health-capability-edges.yml
  title: Turquoise Health Business Capability Map
  type: CapabilityMap
  url: capabilities/turquoise-health-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://turquoise.health/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://turquoise.health/api/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://turquoise.health/api/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://turquoise.health/api/docs/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://turquoise.health/api/docs/start-building/
- group: company
  title: ''
  type: Blog
  url: https://turquoise.health/resources/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/turquoisehealth
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/turquoise-health/
- group: other
  title: ''
  type: X
  url: https://twitter.com/TurquoiseHC
- group: commercial
  title: ''
  type: Pricing
  url: https://turquoise.health/plans/providers
- group: start
  title: ''
  type: SignUp
  url: https://turquoise.health/signup/?signupContext=api
- group: commercial
  title: ''
  type: TermsOfService
  url: https://turquoise.health/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://turquoise.health/legal/privacy-policy
- group: agent
  href: https://artifacts.apis.io/turquoise-health/llms/turquoise-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/turquoise-health-llms.txt
- group: agent
  href: https://artifacts.apis.io/turquoise-health/mcp/turquoise-health-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/turquoise-health-mcp.yml
- group: build
  href: https://artifacts.apis.io/turquoise-health/mcp/turquoise-health-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/turquoise-health-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/turquoise-health/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/turquoise-health/authentication/turquoise-health-authentication.yml
  title: ''
  type: Authentication
  url: authentication/turquoise-health-authentication.yml
- group: auth
  href: https://artifacts.apis.io/turquoise-health/scopes/turquoise-health-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/turquoise-health-scopes.yml
- group: design
  href: https://artifacts.apis.io/turquoise-health/conventions/turquoise-health-conventions.yml
  title: ''
  type: Conventions
  url: conventions/turquoise-health-conventions.yml
- group: design
  href: https://artifacts.apis.io/turquoise-health/errors/turquoise-health-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/turquoise-health-problem-types.yml
- group: design
  href: https://artifacts.apis.io/turquoise-health/lifecycle/turquoise-health-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/turquoise-health-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/turquoise-health/conformance/turquoise-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/turquoise-health-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://app.vanta.com/turquoise.health/trust/4eadhio8ef1h3zwumb77kp
- group: auth
  href: https://artifacts.apis.io/turquoise-health/security/turquoise-health-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/turquoise-health-trust-center.yml
- group: design
  href: https://artifacts.apis.io/turquoise-health/data-model/turquoise-health-data-model.yml
  title: ''
  type: DataModel
  url: data-model/turquoise-health-data-model.yml
- group: start
  href: https://artifacts.apis.io/turquoise-health/sandbox/turquoise-health-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/turquoise-health-sandbox.yml
- group: other
  href: https://artifacts.apis.io/turquoise-health/overlays/turquoise-health-consumer-pricing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/turquoise-health-consumer-pricing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/turquoise-health/well-known/turquoise-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/turquoise-health-well-known.yml
- group: agent
  href: https://artifacts.apis.io/turquoise-health/agentic-access/turquoise-health-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/turquoise-health-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/turquoise-health/security/turquoise-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/turquoise-health-domain-security.yml
- group: build
  href: https://artifacts.apis.io/turquoise-health/packages/turquoise-health-packages.yml
  title: ''
  type: Packages
  url: packages/turquoise-health-packages.yml
- group: commercial
  href: https://artifacts.apis.io/turquoise-health/plans/turquoise-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/turquoise-health-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/turquoise-health/rate-limits/turquoise-health-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/turquoise-health-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/turquoise-health/finops/turquoise-health-finops.yml
  title: ''
  type: FinOps
  url: finops/turquoise-health-finops.yml
- group: commercial
  href: https://artifacts.apis.io/turquoise-health/terms/turquoise-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/turquoise-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/turquoise-health/privacy/turquoise-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/turquoise-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/turquoise-health/compliance/turquoise-health-compliance.yml
  title: ''
  type: Attestations
  url: compliance/turquoise-health-compliance.yml
- group: other
  href: https://artifacts.apis.io/turquoise-health/eligibility/turquoise-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/turquoise-health-eligibility.yml
created: '2026-06-13'
description: Turquoise Health is a healthcare price transparency platform. Its public developer surface is the Consumer Pricing API — a documented OpenAPI 3.1.0 REST API at api.turquoise.health covering providers, payers, networks, Standard Service Packages, and cash and insurer-negotiated rates for shoppable services, plus personalized out-of-pocket estimates computed by layering a member's live X12 270/271 eligibility and accumulators onto a negotiated rate. The same OAuth 2.0 client-credentials token also authenticates a hosted Model Context Protocol server at consumer-mcp.turquoise.health, which exposes five workflow-shaped pricing tools to AI agents. Turquoise also sells platform tiers for market intelligence, contract intelligence and precision contracting to providers, payers and life sciences organizations, generates CMS-compliant machine-readable files, and publishes free public tools including the Medicare Pricer, payer transparency scores and a hospital transparency tracker.
finops:
- has_sources: true
  method: derived
  name: Turquoise Health Finops
  primary_unit: ''
  service_category: ''
  slug: turquoise-health-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/turquoise-health.png
jsonld:
- class_count: 17
  name: Turquoise Health Context
  property_count: 38
  slug: turquoise-health-context
layout: provider
mcp_servers:
- description: Remote MCP server at consumer-mcp.turquoise.health over streamable HTTP requiring OAuth; 5 tools listed.
  name: Turquoise Consumer Pricing MCP
  slug: turquoise-consumer-pricing-mcp
modified: '2026-08-14'
name: Turquoise Health
nav: Providers
network: true
overview: 'Turquoise Health publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Consumer Pricing API, and 2 more. Tagged areas include Healthcare, Price Transparency, Hospital Rates, Payer Rates, and Machine-Readable Files.


  The Turquoise Health catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Turquoise Health''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, authentication, and 33 more developer resources.'
plans:
- name: Turquoise Health Plans Pricing
  plan_count: 7
  slug: turquoise-health-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: Turquoise Health Rate Limits
  slug: turquoise-health-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Turquoise Health API Rules
  rule_count: 55
  severity_counts:
    error: 50
    hint: 0
    info: 3
    warn: 2
  slug: turquoise-health-rules
scopes:
- name: Turquoise Health Scopes
  scope_count: 2
  slug: turquoise-health-scopes
  summary_line: 2 scopes · clientCredentials
score:
  band: strong
  composite: 57.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.69
      facet: regulatory
      mean: 12.1
      score: 23.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.45
  coverage:
    artifact_dirs: 38
    catalog_earned: 64.5
    catalog_earned_first_party: 12.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 77.7
    contract_governance: 31.8
    contract_quality: 68.0
    developer_ergonomics: 59.9
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 57.4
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
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 23.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/turquoise-health/turquoise-health-2026-08-17T082500.png
security:
- kind: authentication
  name: Turquoise Health Authentication
  slug: turquoise-health-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Turquoise Health Domain Security
  slug: turquoise-health-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Turquoise Health Trust Center
  slug: turquoise-health-trust-center
  summary_line: SOC 2 Type II, HIPAA
skill_count: 3
skills:
- name: Connect to the Turquoise Consumer Pricing MCP server
  slug: turquoise-health-connect-the-mcp-server
  url: https://artifacts.apis.io/turquoise-health/skills/turquoise-health-connect-the-mcp-server.md
- name: Produce a personalized out-of-pocket estimate
  slug: turquoise-health-personalized-out-of-pocket-estimate
  url: https://artifacts.apis.io/turquoise-health/skills/turquoise-health-personalized-out-of-pocket-estimate.md
- name: Price a shoppable healthcare service
  slug: turquoise-health-price-a-shoppable-service
  url: https://artifacts.apis.io/turquoise-health/skills/turquoise-health-price-a-shoppable-service.md
slug: turquoise-health
tags:
- Healthcare
- Price Transparency
- Hospital Rates
- Payer Rates
- Machine-Readable Files
- FHIR
- Health Insurance
- Negotiated Rates
- Out-of-Pocket Costs
- MRF
- Consumer Pricing
- MCP
- Eligibility
- Standard Service Packages
- HIPAA
website: https://turquoise.health/
---
