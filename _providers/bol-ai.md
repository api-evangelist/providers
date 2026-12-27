---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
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
  score: 37.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Bol.ai Agentic Access
  operation_count: 15
  slug: bol-ai-agentic-access
  summary_line: 15 operations · 8 acting
api_count: 1
apis:
- baseURL: https://bol.ai
  baseurl_source: declared
  description: The Billing API from Bol.ai — 1 operation(s) for billing.
  name: Bol.ai Billing API
  slug: bol-ai-billing-api
- baseURL: https://bol.ai
  baseurl_source: declared
  description: The Bol API from Bol.ai — 7 operation(s) for bol.
  name: Bol.ai Bol API
  slug: bol-ai-bol-api
- baseURL: https://bol.ai
  baseurl_source: declared
  description: The Mcp API from Bol.ai — 1 operation(s) for mcp.
  name: Bol.ai MCP API
  slug: bol-ai-mcp-api
- baseURL: https://bol.ai
  baseurl_source: declared
  description: The Me API from Bol.ai — 2 operation(s) for me.
  name: Bol.ai Me API
  slug: bol-ai-me-api
- baseURL: https://bol.ai
  baseurl_source: declared
  description: The Usage API from Bol.ai — 1 operation(s) for usage.
  name: Bol.ai Usage API
  slug: bol-ai-usage-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/bol-ai/capabilities/bol-ai-capability-edges.yml
  title: Bol.ai Business Capability Map
  type: CapabilityMap
  url: capabilities/bol-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/bol-ai/agentic-access/bol-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bol-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/bol-ai/plans/bol-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bol-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bol-ai/rules/bol-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/bol-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/bol-ai/json-ld/bol-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bol-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/bol-ai/vocabulary/bol-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bol-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/bol-ai/data-model/bol-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bol-ai-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://bol.ai/privacy/
- group: design
  href: https://artifacts.apis.io/bol-ai/errors/bol-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bol-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bol-ai/conformance/bol-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bol-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bol-ai/llms/bol-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bol-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/bol-ai/well-known/bol-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bol-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/bol-ai/well-known/bol-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bol-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/bol-ai/hosts/bol-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bol-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/bol-ai/vendors/bol-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bol-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bol.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bol.ai/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://bol.ai/pricing.md
- group: docs
  title: ''
  type: APIReference
  url: https://bol.ai/docs/
- group: auth
  href: https://artifacts.apis.io/bol-ai/authentication/bol-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bol-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bol-ai/security/bol-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bol-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bol-ai/security/bol-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bol-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bol.ai/
- group: commercial
  href: https://artifacts.apis.io/bol-ai/terms/bol-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bol-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bol-ai/privacy/bol-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bol-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bol-ai/eligibility/bol-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bol-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bol-ai/ai-preferences/bol-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bol-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bol-ai/data-license/bol-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bol-ai-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://bol.ai/.well-known/agent-skills/index.json
created: '2026-11-02'
description: Bol.ai provides an AI‑powered Bill of Lading extraction service that transforms PDFs, scans or photos of freight documents into structured JSON or CSV data. It helps freight forwarders, customs brokers and logistics companies automate data entry, reducing manual re‑typing and errors. The platform offers API keys, free trial credits, and supports EU data residency. Documentation, pricing, and a machine‑readable llms.txt are publicly available.
finops:
- has_sources: true
  method: derived
  name: Bol.ai Finops
  primary_unit: subscription
  service_category: ''
  slug: bol-ai-finops
  template: false
image: https://bol.ai/img/og.png
json_schemas:
- name: ExtractedDocument
  property_count: 0
  slug: bol-ai-extracted-document
jsonld:
- class_count: 10
  name: Bol Ai Context
  property_count: 70
  slug: bol-ai-context
layout: provider
modified: '2026-11-02'
name: Bol.ai
nav: Providers
network: true
overview: 'Bol.ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Billing API, Bol API, MCP API, and 2 more. Tagged areas include Freight Documents, Data Extraction, Bill of Lading, and 3PL.


  The Bol.ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Bol.ai''s developer surface includes pricing, API reference, authentication, and 26 more developer resources.'
plans:
- name: Bol.ai Plans Pricing
  plan_count: 4
  slug: bol-ai-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Bol.ai API Rules
  rule_count: 43
  severity_counts:
    error: 37
    hint: 0
    info: 2
    warn: 4
  slug: bol-ai-rules
score:
  band: developing
  composite: 51.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.18
  coverage:
    artifact_dirs: 32
    catalog_earned: 69.2
    catalog_earned_first_party: 12.0
    catalog_gap: 45.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 35.6
    contract_quality: 67.6
    developer_ergonomics: 24.9
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 51.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Bol.ai Authentication
  slug: bol-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Bol.ai Domain Security
  slug: bol-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Bol.ai Vulnerability Disclosure
  slug: bol-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: bol-ai
tags:
- Freight Documents
- Data Extraction
- Bill of Lading
- 3PL
website: https://bol.ai/
---
