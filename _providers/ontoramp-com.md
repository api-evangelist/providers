---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: ontoramp-com Agentic Access
  operation_count: 10
  slug: ontoramp-com-agentic-access
  summary_line: 10 operations · 10 acting
api_count: 1
apis:
- baseURL: https://mcp.ontoramp.com
  baseurl_source: declared
  description: Agent-initiated purchase. Mint a Stripe Checkout link for a self-serve plan; payment completes on Stripe's hosted page (no API key required).
  name: ontoramp-com Commerce API
  slug: ontoramp-com-commerce-api
- baseURL: https://mcp.ontoramp.com
  baseurl_source: declared
  description: 'Request an assessment, submit a full tenant-isolated assessment questionnaire (Developer tier or above), log consequential decisions to a governed decision record, and evaluate decisions against your '
  name: ontoramp-com Decision Intelligence API
  slug: ontoramp-com-decision-intelligence-api
- baseURL: https://mcp.ontoramp.com
  baseurl_source: declared
  description: 'Governance maturity gap analysis, document compliance linting, and evidence-linked governance briefs. SOC 2 readiness, ISO 27001, NIST CSF. Free tier: fair-use monthly allowance.'
  name: ontoramp-com Governance Evaluator API
  slug: ontoramp-com-governance-evaluator-api
- baseURL: https://mcp.ontoramp.com
  baseurl_source: declared
  description: 'Search and traverse the client-safe tier of OntoRamp''s governed knowledge base for architecture assessment, compliance mapping, and control analysis. Free tier: fair-use monthly allowance.'
  name: ontoramp-com Knowledge Graph API
  slug: ontoramp-com-knowledge-graph-api
- baseURL: https://mcp.ontoramp.com
  baseurl_source: declared
  description: 'Run governance maturity simulations and retrieve domain-level assessment verdicts with evidence-backed rationale. Free tier: fair-use allowance; running projections is Org tier.'
  name: ontoramp-com Projection Engine API
  slug: ontoramp-com-projection-engine-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/ontoramp-com/capabilities/ontoramp-com-capability-edges.yml
  title: ontoramp-com Business Capability Map
  type: CapabilityMap
  url: capabilities/ontoramp-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ontoramp-com/mcp/ontoramp-com-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/ontoramp-com-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ontoramp-com/agentic-access/ontoramp-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ontoramp-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/ontoramp-com/plans/ontoramp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ontoramp-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ontoramp-com/rules/ontoramp-com-rules.yml
  title: ''
  type: Spectral
  url: rules/ontoramp-com-rules.yml
- group: design
  href: https://artifacts.apis.io/ontoramp-com/json-ld/ontoramp-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ontoramp-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/ontoramp-com/vocabulary/ontoramp-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ontoramp-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ontoramp-com/data-model/ontoramp-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ontoramp-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/ontoramp-com/conventions/ontoramp-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ontoramp-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/ontoramp-com/conventions/ontoramp-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ontoramp-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ontoramp-com/authentication/ontoramp-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ontoramp-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/ontoramp-com/errors/ontoramp-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ontoramp-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ontoramp-com/conformance/ontoramp-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ontoramp-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ontoramp-com/llms/ontoramp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ontoramp-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/ontoramp-com/well-known/ontoramp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ontoramp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ontoramp-com/hosts/ontoramp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ontoramp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ontoramp-com/vendors/ontoramp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ontoramp-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ontoramp.com/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://ontoramp.com/support
- group: auth
  title: ''
  type: Security
  url: https://ontoramp.com/legal/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ontoramp.com/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://ontoramp.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://ontoramp.com/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://ontoramp.com/docs
- group: auth
  href: https://artifacts.apis.io/ontoramp-com/security/ontoramp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ontoramp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ontoramp.com/
- group: commercial
  href: https://artifacts.apis.io/ontoramp-com/terms/ontoramp-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ontoramp-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ontoramp-com/privacy/ontoramp-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ontoramp-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ontoramp-com/eligibility/ontoramp-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ontoramp-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ontoramp-com/ai-preferences/ontoramp-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ontoramp-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ontoramp-com/data-license/ontoramp-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ontoramp-com-data-license.yml
created: '2026-10-29'
description: OntoRamp provides a governance operating system for agentic AI, offering tools to assess, certify, and roadmap governance integrity. The platform delivers a 3D governance simulation, certification programs, and a marketplace of governance tools, helping organizations ensure responsible AI deployment and compliance with emerging standards.
finops:
- has_sources: true
  method: derived
  name: ontoramp-com Finops
  primary_unit: subscription
  service_category: ''
  slug: ontoramp-com-finops
  template: false
image: https://ontoramp.com/opengraph-image?aa455c3aac66d993
json_schemas:
- name: CheckoutLink
  property_count: 1
  slug: ontoramp-com-checkout-link
- name: CheckoutRequest
  property_count: 5
  slug: ontoramp-com-checkout-request
- name: McpRequest
  property_count: 4
  slug: ontoramp-com-mcp-request
- name: McpResponse
  property_count: 3
  slug: ontoramp-com-mcp-response
jsonld:
- class_count: 19
  name: Ontoramp Com Context
  property_count: 48
  slug: ontoramp-com-context
layout: provider
modified: '2026-10-29'
name: ontoramp-com
nav: Providers
network: true
overview: 'ontoramp-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Commerce API, Decision Intelligence API, Governance Evaluator API, and 2 more. Tagged areas include Company, AI Governance, AI Agents, Compliance, and Certification.


  The ontoramp-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ontoramp-com''s developer surface includes authentication, support, pricing, getting-started guide, API reference, and 26 more developer resources.'
plans:
- name: ontoramp-com Plans Pricing
  plan_count: 6
  slug: ontoramp-com-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: ontoramp-com API Rules
  rule_count: 14
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 1
  slug: ontoramp-com-rules
score:
  band: developing
  composite: 50.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.83
  coverage:
    artifact_dirs: 32
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 68.7
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ontoramp-com/ontoramp-com-2026-11-03T140614.png
security:
- kind: authentication
  name: ontoramp-com Authentication
  slug: ontoramp-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ontoramp-com Domain Security
  slug: ontoramp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ontoramp-com
tags:
- Company
- AI Governance
- AI Agents
- Compliance
- Certification
website: https://ontoramp.com/
---
