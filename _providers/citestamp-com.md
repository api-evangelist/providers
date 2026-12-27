---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: CiteStamp Agentic Access
  operation_count: 8
  slug: citestamp-com-agentic-access
  summary_line: 8 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.citestamp.com/api/v1
  baseurl_source: declared
  description: 'Typed, paged claims about a scholarly work over REST: edges_about, what_supports, what_refutes, what_cites and references_of, plus a public claim-status read. Anonymous at 10 requests a minute per IP;'
  name: CiteStamp Ask API
  slug: citestamp-com-api
- description: Model Context Protocol server over Streamable HTTP with the same five graph tools, plus retraction_listing (a dated Retraction Watch lookup) and check_reference (does a reference resolve to a real wor
  name: CiteStamp MCP server
  slug: citestamp-com-mcp
- baseURL: https://api.citestamp.com/api/v1
  baseurl_source: declared
  description: A reference list in, per reference the check_reference verdict out (found, confirm, not found in the named sources, or couldn't check), checked against Crossref, DataCite and doi.org (and PubMed for a
  name: CiteStamp reference-check API
  slug: citestamp-com-check
artifact_total: 21
common:
- group: operate
  href: https://artifacts.apis.io/citestamp-com/rate-limits/citestamp-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/citestamp-com-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/citestamp-com/agentic-access/citestamp-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/citestamp-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/citestamp-com/finops/citestamp-com-finops.yml
  title: ''
  type: FinOps
  url: finops/citestamp-com-finops.yml
- group: design
  href: https://artifacts.apis.io/citestamp-com/errors/citestamp-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/citestamp-com-problem-types.yml
- group: build
  href: https://artifacts.apis.io/citestamp-com/mcp/citestamp-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/citestamp-com-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/citestamp-com/well-known/citestamp-com-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/citestamp-com-mcp-security.txt
- group: build
  href: https://artifacts.apis.io/citestamp-com/integrations/citestamp-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/citestamp-com-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/citestamp-com/authentication/citestamp-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/citestamp-com-authentication.yml
- group: other
  href: https://artifacts.apis.io/citestamp-com/capabilities/citestamp-com-capability-edges.yml
  title: CiteStamp Business Capability Map
  type: CapabilityMap
  url: capabilities/citestamp-com-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/citestamp-com/well-known/citestamp-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/citestamp-com-security.txt
- group: auth
  href: https://artifacts.apis.io/citestamp-com/well-known/citestamp-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/citestamp-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/citestamp-com/well-known/citestamp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/citestamp-com-well-known.yml
- group: auth
  href: https://artifacts.apis.io/citestamp-com/security/citestamp-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/citestamp-com-vulnerability-disclosure.yml
- group: start
  title: ''
  type: Portal
  url: https://citestamp.com/for-ai
- group: docs
  title: ''
  type: Documentation
  url: https://citestamp.com/how-it-works
- group: docs
  title: ''
  type: APIReference
  url: https://citestamp.com/for-ai
- group: start
  title: ''
  type: GettingStarted
  url: https://citestamp.com/ground
- group: auth
  title: ''
  type: Authentication
  url: https://citestamp.com/for-ai
- group: operate
  title: ''
  type: RateLimits
  url: https://citestamp.com/for-ai
- group: start
  title: ''
  type: Console
  url: https://citestamp.com/ask
- group: build
  title: ''
  type: Integrations
  url: https://citestamp.com/get
- group: start
  title: ''
  type: Login
  url: https://citestamp.com/account
- group: auth
  title: ''
  type: Security
  url: https://citestamp.com/.well-known/security.txt
- group: operate
  title: ''
  type: Support
  url: https://citestamp.com/about
- group: design
  title: ''
  type: Vocabulary
  url: https://citestamp.com/.well-known/citestamp.json
- group: agent
  title: ''
  type: LLMsTxt
  url: https://citestamp.com/llms.txt
- group: other
  title: ''
  type: APICatalog
  url: https://citestamp.com/.well-known/api-catalog
- group: commercial
  href: https://artifacts.apis.io/citestamp-com/plans/citestamp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/citestamp-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/citestamp-com/rules/citestamp-com-rules.yml
  title: ''
  type: Spectral
  url: rules/citestamp-com-rules.yml
- group: design
  href: https://artifacts.apis.io/citestamp-com/json-ld/citestamp-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/citestamp-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/citestamp-com/vocabulary/citestamp-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/citestamp-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/citestamp-com/data-model/citestamp-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/citestamp-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/citestamp-com/conformance/citestamp-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/citestamp-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/citestamp-com/llms/citestamp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/citestamp-com-llms.txt
- group: other
  href: https://artifacts.apis.io/citestamp-com/hosts/citestamp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/citestamp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/citestamp-com/vendors/citestamp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/citestamp-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://citestamp.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://citestamp.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://citestamp.com/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/citestamp
- group: auth
  href: https://artifacts.apis.io/citestamp-com/security/citestamp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/citestamp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://citestamp.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://citestamp.com/pricing
- group: commercial
  href: https://artifacts.apis.io/citestamp-com/terms/citestamp-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/citestamp-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/citestamp-com/privacy/citestamp-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/citestamp-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/citestamp-com/eligibility/citestamp-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/citestamp-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/citestamp-com/ai-preferences/citestamp-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/citestamp-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/citestamp-com/data-license/citestamp-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/citestamp-com-data-license.yml
- group: other
  title: ''
  type: APIsJSON
  url: https://citestamp.com/apis.json
created: '2026-11-03'
description: 'CiteStamp is a public citation graph of typed claims about scholarly works, with a free reference checker. Every claim carries a tier: asserted claims are signed by a named researcher on an append-only public log, and inferred claims come from open scholarly metadata. The Ask API and the MCP server answer, for any DOI, what cites it, what it cites, and what supports or refutes it. No key is needed to start. Operated by 3Rivers Enterprises LLC; the Ask API and MCP server are anonymous at 10 requests a minute per IP, and a Pro token raises the limit.'
finops:
- has_sources: true
  method: derived
  name: CiteStamp Finops
  primary_unit: subscription
  service_category: ''
  slug: citestamp-com-finops
  template: false
image: https://citestamp.com/assets/og-card.png
json_schemas:
- name: AskRequest
  property_count: 5
  slug: citestamp-com-ask-request
- name: CheckRequest
  property_count: 1
  slug: citestamp-com-check-request
- name: CheckResponse
  property_count: 7
  slug: citestamp-com-check-response
- name: ClaimedResponse
  property_count: 4
  slug: citestamp-com-claimed-response
- name: EdgesAboutRequest
  property_count: 7
  slug: citestamp-com-edges-about-request
- name: HealthResponse
  property_count: 4
  slug: citestamp-com-health-response
- name: PostApiV1AskEdgesAboutRequest
  property_count: 3
  slug: citestamp-com-post-api-v1-ask-edges-about-request
- name: PostApiV1AskEdgesAboutResponse
  property_count: 5
  slug: citestamp-com-post-api-v1-ask-edges-about-response
jsonld:
- class_count: 2
  name: Citestamp Com Context
  property_count: 7
  slug: citestamp-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.citestamp.com; 7 tools listed.
  name: CiteStamp MCP server
  slug: citestamp
modified: '2026-12-06'
name: CiteStamp
nav: Providers
network: true
overview: 'CiteStamp publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Ask API, reference-check API, and 1 more. Tagged areas include Citation Graph, Scholarly Metadata, Bibliography Checking, AI Integration, and Publishers.


  The CiteStamp catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CiteStamp''s developer surface includes authentication, developer portal, documentation, API reference, getting-started guide, developer console, support, and 42 more developer resources.'
plans:
- name: CiteStamp Plans Pricing
  plan_count: 2
  slug: citestamp-com-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 3
  name: CiteStamp Rate Limits
  slug: citestamp-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: CiteStamp API Rules
  rule_count: 67
  severity_counts:
    error: 61
    hint: 0
    info: 4
    warn: 2
  slug: citestamp-com-rules
score:
  band: strong
  composite: 59.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.81
      facet: regulatory
      mean: 13.3
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.2
  coverage:
    artifact_dirs: 35
    catalog_earned: 79.8
    catalog_earned_first_party: 20.0
    catalog_gap: 35.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 52.7
    developer_ergonomics: 60.5
    discoverability: 93.3
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 50.0
      derived: 1
      marker_coverage: 100.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: CiteStamp Authentication
  slug: citestamp-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: CiteStamp Domain Security
  slug: citestamp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: CiteStamp Vulnerability Disclosure
  slug: citestamp-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: citestamp-com
tags:
- Citation Graph
- Scholarly Metadata
- Bibliography Checking
- AI Integration
- Publishers
- Research Integrity
- DOI
- Open Data
- MCP
website: https://citestamp.com/
---
