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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    operation_distinctiveness: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Machine-readable contract for APIR services via MCP JSON-RPC.
  name: APIR MCP
  slug: apir-mcp
- baseURL: https://podncdlwtknujadrtsxz.supabase.co/functions/v1/Audit
  baseurl_source: declared
  description: 'APIR API as documented publicly: 22 operations. Contract generated from the documentation by API Evangelist (2026-11-01); not the provider''s own document.'
  name: APIR API
  slug: apir-ai-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/apir-ai/capabilities/apir-ai-capability-edges.yml
  title: APIR Business Capability Map
  type: CapabilityMap
  url: capabilities/apir-ai-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/apir-ai/rules/apir-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/apir-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/apir-ai/json-ld/apir-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/apir-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/apir-ai/vocabulary/apir-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/apir-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/apir-ai/data-model/apir-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/apir-ai-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://apir.ai/trust
- group: auth
  title: ''
  type: Security
  url: https://apir.ai/trust#disclosure
- group: design
  href: https://artifacts.apis.io/apir-ai/conformance/apir-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apir-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/apir-ai/llms/apir-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/apir-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/apir-ai/mcp/apir-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/apir-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/apir-ai/well-known/apir-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/apir-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/apir-ai/well-known/apir-ai-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/apir-ai-api-security.txt
- group: agent
  href: https://artifacts.apis.io/apir-ai/well-known/apir-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/apir-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/apir-ai/hosts/apir-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apir-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/apir-ai/vendors/apir-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/apir-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://apir.ai/login
- group: auth
  href: https://artifacts.apis.io/apir-ai/security/apir-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/apir-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/apir-ai/security/apir-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apir-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apir-ai/security/apir-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apir-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://apir.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apir.ai/docs
- group: docs
  title: ''
  type: Documentation
  url: https://apir.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://apir.ai/docs
- group: company
  title: ''
  type: Blog
  url: https://apir.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apir-ai
- group: commercial
  title: ''
  type: Pricing
  url: https://apir.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://apir.ai/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://apir.ai/legal/privacy
- group: commercial
  href: https://artifacts.apis.io/apir-ai/terms/apir-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apir-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/apir-ai/privacy/apir-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/apir-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/apir-ai/eligibility/apir-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/apir-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/apir-ai/ai-preferences/apir-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/apir-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/apir-ai/data-license/apir-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apir-ai-data-license.yml
created: '2026-11-01'
description: APIR is the evidence record for AI agents. It provides a tamper‑evident work history for each AI, signed with Ed25519 keys and anchored by RFC 3161 timestamps. Buyers, auditors and insurers can verify an agent’s credentials without trusting the provider. The platform also offers file sealing, business‑seller financial checks, and integrates with existing AI workflows. Founded in 2025 by RIPA PTY LTD, APIR aims to bring transparency and trust to autonomous systems.
image: https://apir.ai/images/brand/1200x1200.png
json_schemas:
- name: GetApiV1ProfileResponse
  property_count: 5
  slug: apir-ai-get-api-v1-profile-response
- name: GetApiV1ResolveResponse
  property_count: 10
  slug: apir-ai-get-api-v1-resolve-response
- name: PostApiV1EventsRequest
  property_count: 2
  slug: apir-ai-post-api-v1-events-request
- name: PostApiV1EventsResponse
  property_count: 2
  slug: apir-ai-post-api-v1-events-response
- name: PostApiV1ResolveRequest
  property_count: 2
  slug: apir-ai-post-api-v1-resolve-request
- name: PostApiV1SealRequest
  property_count: 7
  slug: apir-ai-post-api-v1-seal-request
jsonld:
- class_count: 10
  name: Apir Ai Context
  property_count: 34
  slug: apir-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at apir.ai.
  name: APIR MCP Server
  slug: apir-ai-mcp-yml
modified: '2026-11-01'
name: APIR
nav: Providers
network: true
overview: 'APIR is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Evidence, Audit, Security, and Blockchain.


  The APIR catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  APIR''s developer surface includes documentation, API reference, engineering blog, pricing, and 29 more developer resources.'
plans:
- name: APIR Plans Pricing
  plan_count: 0
  slug: apir-ai-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: APIR Rate Limits
  slug: apir-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: APIR API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: apir-ai-rules
score:
  band: developing
  composite: 40.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 15.1
      score: 27.9
      weight: 0.15
    base: 38.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.48
  coverage:
    artifact_dirs: 37
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 27.9
    discoverability: 85.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apir-ai/apir-ai-2026-12-08T192440.png
security:
- kind: authentication
  name: APIR Authentication
  slug: apir-ai-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: APIR Domain Security
  slug: apir-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: APIR Vulnerability Disclosure
  slug: apir-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: APIR Trust Center
  slug: apir-ai-trust-center
  summary_line: trust center published
slug: apir-ai
tags:
- Artificial Intelligence
- Evidence
- Audit
- Security
- Blockchain
website: https://apir.ai/
---
