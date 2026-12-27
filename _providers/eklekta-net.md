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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 34.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 1
  name: Eklekta VendorCheck Agentic Access
  operation_count: 10
  slug: eklekta-net-agentic-access
  summary_line: 10 operations · 4 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://vendorcheck.eklekta.net
  baseurl_source: declared
  description: Check supplier tax IDs and company status against official registers, watch suppliers for changes with nightly re-checks, receive signed webhook events, and retrieve sealed receipts for every check.
  name: VendorCheck API
  slug: vendorcheck-api
- description: Remote streamable-HTTP MCP server (registry name net.eklekta.vendorcheck/vendorcheck) exposing supplier checks, watchlist, change events and receipts as tools for AI assistants and agents.
  name: VendorCheck MCP Server
  slug: vendorcheck-mcp
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/eklekta-net/agentic-access/eklekta-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/eklekta-net-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/eklekta-net/rate-limits/eklekta-net-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/eklekta-net-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/eklekta-net/plans/eklekta-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/eklekta-net-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/eklekta-net/rules/eklekta-net-rules.yml
  title: ''
  type: Spectral
  url: rules/eklekta-net-rules.yml
- group: design
  href: https://artifacts.apis.io/eklekta-net/json-ld/eklekta-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/eklekta-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/eklekta-net/vocabulary/eklekta-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/eklekta-net-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/eklekta-net/data-model/eklekta-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/eklekta-net-data-model.yml
- group: design
  href: https://artifacts.apis.io/eklekta-net/conventions/eklekta-net-conventions.yml
  title: ''
  type: Conventions
  url: conventions/eklekta-net-conventions.yml
- group: design
  href: https://artifacts.apis.io/eklekta-net/errors/eklekta-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/eklekta-net-problem-types.yml
- group: design
  href: https://artifacts.apis.io/eklekta-net/conformance/eklekta-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eklekta-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/eklekta-net/llms/eklekta-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eklekta-net-llms.txt
- group: build
  href: https://artifacts.apis.io/eklekta-net/mcp/eklekta-net-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/eklekta-net-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/eklekta-net/mcp/eklekta-net-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/eklekta-net-mcp.yml
- group: other
  href: https://artifacts.apis.io/eklekta-net/hosts/eklekta-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eklekta-net-hosts.yml
- group: auth
  href: https://artifacts.apis.io/eklekta-net/authentication/eklekta-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eklekta-net-authentication.yml
- group: auth
  href: https://artifacts.apis.io/eklekta-net/security/eklekta-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eklekta-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vendorcheck.eklekta.net/
- group: docs
  title: ''
  type: APIReference
  url: https://vendorcheck.eklekta.net/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://vendorcheck.eklekta.net/guides/
- group: commercial
  title: ''
  type: Pricing
  url: https://vendorcheck.eklekta.net/pricing/
- group: start
  title: ''
  type: Login
  url: https://vendorcheck.eklekta.net/account/
- group: start
  title: ''
  type: SignUp
  url: https://vendorcheck.eklekta.net/get-key/
- group: operate
  title: ''
  type: Support
  url: https://vendorcheck.eklekta.net/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vendorcheck.eklekta.net/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vendorcheck.eklekta.net/privacy/
created: '2026-12-17'
description: Eklekta VendorCheck, run by TRM MAGURA (Alba Iulia, Romania) under the Eklekta brand, is a business-only API that checks supplier tax and company registrations against official national registers in one answer format, re-checks watched suppliers nightly with webhook alerts, and issues sealed Ed25519-signed, hash-chained, RFC 3161-timestamped receipts for every check. It ships an OpenAPI 3.1 contract, an llms.txt index and a remote MCP server.
image: https://vendorcheck.eklekta.net/og.png
json_schemas:
- name: CheckAnswer
  property_count: 11
  slug: eklekta-net-check-answer
- name: CheckRequest
  property_count: 4
  slug: eklekta-net-check-request
- name: Country
  property_count: 0
  slug: eklekta-net-country
- name: Receipt
  property_count: 11
  slug: eklekta-net-receipt
- name: WatchItem
  property_count: 7
  slug: eklekta-net-watch-item
jsonld:
- class_count: 5
  name: Eklekta Net Context
  property_count: 25
  slug: eklekta-net-context
layout: provider
mcp_servers:
- description: Remote MCP server at vendorcheck.eklekta.net over streamable HTTP requiring an API key; 8 tools listed.
  name: Eklekta VendorCheck MCP Server
  slug: eklekta-vendorcheck-mcp-server
modified: '2026-12-17'
name: Eklekta VendorCheck
nav: Providers
network: true
overview: 'Eklekta VendorCheck publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including VendorCheck API, and 1 more. Tagged areas include Company, Vendor Verification, Tax ID, KYB, and Compliance.


  The Eklekta VendorCheck catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Eklekta VendorCheck''s developer surface includes authentication, API reference, documentation, pricing, signup flow, support, and 19 more developer resources.'
plans:
- name: Eklekta VendorCheck Plans Pricing
  plan_count: 5
  slug: eklekta-net-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 2
  name: Eklekta VendorCheck Rate Limits
  slug: eklekta-net-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Eklekta VendorCheck API Rules
  rule_count: 53
  severity_counts:
    error: 48
    hint: 0
    info: 2
    warn: 3
  slug: eklekta-net-rules
score:
  band: developing
  composite: 50.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.79
      facet: regulatory
      mean: 15.1
      score: 20.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.46
  coverage:
    artifact_dirs: 21
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 75.6
    developer_ergonomics: 32.6
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Eklekta VendorCheck Authentication
  slug: eklekta-net-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Eklekta VendorCheck Domain Security
  slug: eklekta-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: eklekta-net
tags:
- Company
- Vendor Verification
- Tax ID
- KYB
- Compliance
- MCP
- Webhook
website: https://vendorcheck.eklekta.net/
---
