---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Magist API provides access to regulatory requirement data via its MCP streaming endpoint.
  name: Magist API
  slug: magist-api
- description: 'Magist API as documented publicly: 63 operations. Contract generated from the documentation by API Evangelist (2026-11-17); not the provider''s own document.'
  name: Magist API
  slug: magist-io-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/magist-io/capabilities/magist-io-capability-edges.yml
  title: Magist Business Capability Map
  type: CapabilityMap
  url: capabilities/magist-io-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/magist-io/plans/magist-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/magist-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/magist-io/rules/magist-io-rules.yml
  title: ''
  type: Spectral
  url: rules/magist-io-rules.yml
- group: design
  href: https://artifacts.apis.io/magist-io/json-ld/magist-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/magist-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/magist-io/vocabulary/magist-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/magist-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/magist-io/data-model/magist-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/magist-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/magist-io/conformance/magist-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/magist-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/magist-io/llms/magist-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/magist-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/magist-io/mcp/magist-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/magist-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/magist-io/well-known/magist-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/magist-io-security.txt
- group: agent
  href: https://artifacts.apis.io/magist-io/well-known/magist-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/magist-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/magist-io/hosts/magist-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/magist-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/magist-io/vendors/magist-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/magist-io-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://magist.io/security
- group: build
  title: ''
  type: SDKs
  url: https://magist.io/sdk
- group: company
  title: ''
  type: Newsroom
  url: https://magist.io/press/magist-logo.svg
- group: docs
  title: ''
  type: Documentation
  url: https://magist.io/guides
- group: operate
  title: ''
  type: ChangeLog
  url: https://magist.io/changelog
- group: auth
  href: https://artifacts.apis.io/magist-io/security/magist-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/magist-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/magist-io/security/magist-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/magist-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/magist-io/security/magist-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/magist-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://magist.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://magist.io/developers
- group: docs
  title: ''
  type: APIReference
  url: https://magist.io/api-docs
- group: commercial
  title: ''
  type: Pricing
  url: https://magist.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://magist.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://magist.io/privacy
coverage:
  checked: '2026-11-17'
  detail: API documentation at https://magist.io/api-docs is an HTML page without a machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://magist.io/api-docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-17'
description: Magist provides a curated, up‑to‑date database of product‑specific regulatory requirements across dozens of jurisdictions. It helps product teams quickly identify which laws apply to their features, markets, and audiences, offering a transparent methodology, open‑licensed data, and tools for compliance planning. The service is operated by a Washington‑licensed attorney and does not offer legal advice.
image: https://magist.io/api/og
json_schemas:
- name: GetApiComplianceCheckResponse
  property_count: 4
  slug: magist-io-get-api-compliance-check-response
- name: GetRegulationsIdResponse
  property_count: 24
  slug: magist-io-get-regulations-id-response
- name: GetRegulationsResponse
  property_count: 10
  slug: magist-io-get-regulations-response
- name: PostAnalyzeRequest
  property_count: 6
  slug: magist-io-post-analyze-request
- name: PostAnalyzeResponse
  property_count: 4
  slug: magist-io-post-analyze-response
- name: PostSilenceBondRequest
  property_count: 4
  slug: magist-io-post-silence-bond-request
jsonld:
- class_count: 18
  name: Magist Io Context
  property_count: 57
  slug: magist-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at magist.io.
  name: Magist MCP Server
  slug: magist-io-mcp-yml
modified: '2026-11-17'
name: Magist
nav: Providers
network: true
overview: 'Magist is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Legal Tech, Compliance, Regulatory, Software-as-a-Service, and Data.


  The Magist catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Magist''s developer surface includes documentation, changelog, API reference, pricing, and 23 more developer resources.'
plans:
- name: Magist Plans Pricing
  plan_count: 1
  slug: magist-io-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Magist API Rules
  rule_count: 43
  severity_counts:
    error: 37
    hint: 0
    info: 2
    warn: 4
  slug: magist-io-rules
score:
  band: developing
  composite: 41.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    base: 38.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.12
  coverage:
    artifact_dirs: 19
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 32.6
    discoverability: 78.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.1
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/magist-io/magist-io-2026-12-08T225809.png
security:
- kind: domain-security
  name: Magist Domain Security
  slug: magist-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Magist Vulnerability Disclosure
  slug: magist-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Magist Trust Center
  slug: magist-io-trust-center
  summary_line: trust center published
slug: magist-io
tags:
- Legal Tech
- Compliance
- Regulatory
- Software-as-a-Service
- Data
website: https://magist.io/
---
