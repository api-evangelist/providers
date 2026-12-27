---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
    mcp_registry_listing: listed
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Read-only REST access to FlareWatch's analytics (validator scores, FTSO metrics, network stats, prices). No API key required.
  name: FlareWatch Public API
  slug: flarewatch-public-api
- description: 'FlareWatch API as documented publicly: 10 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: FlareWatch API
  slug: flarewatch-io-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/flarewatch-io/capabilities/flarewatch-io-capability-edges.yml
  title: FlareWatch Business Capability Map
  type: CapabilityMap
  url: capabilities/flarewatch-io-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/flarewatch-io/rules/flarewatch-io-rules.yml
  title: ''
  type: Spectral
  url: rules/flarewatch-io-rules.yml
- group: design
  href: https://artifacts.apis.io/flarewatch-io/json-ld/flarewatch-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flarewatch-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/flarewatch-io/vocabulary/flarewatch-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flarewatch-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/flarewatch-io/data-model/flarewatch-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flarewatch-io-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://www.flarewatch.io/docs/security
- group: auth
  href: https://artifacts.apis.io/flarewatch-io/authentication/flarewatch-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flarewatch-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/flarewatch-io/conformance/flarewatch-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flarewatch-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flarewatch-io/llms/flarewatch-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flarewatch-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/flarewatch-io/mcp/flarewatch-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/flarewatch-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/flarewatch-io/well-known/flarewatch-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/flarewatch-io-security.txt
- group: auth
  href: https://artifacts.apis.io/flarewatch-io/well-known/flarewatch-io-flarewatch-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/flarewatch-io-flarewatch-security.txt
- group: agent
  href: https://artifacts.apis.io/flarewatch-io/well-known/flarewatch-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flarewatch-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/flarewatch-io/hosts/flarewatch-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flarewatch-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/flarewatch-io/vendors/flarewatch-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flarewatch-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/flarewatch-io/packages/flarewatch-io-packages.yml
  title: ''
  type: SDKs
  url: packages/flarewatch-io-packages.yml
- group: build
  href: https://artifacts.apis.io/flarewatch-io/packages/flarewatch-io-packages.yml
  title: ''
  type: Packages
  url: packages/flarewatch-io-packages.yml
- group: docs
  title: ''
  type: APIReference
  url: https://www.flarewatch.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/flarewatch-io/security/flarewatch-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/flarewatch-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/flarewatch-io/security/flarewatch-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flarewatch-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flarewatch.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.flarewatch.io/en/docs/install
- group: operate
  title: ''
  type: Support
  url: https://www.flarewatch.io/en/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.flarewatch.io/en/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.flarewatch.io/disclaimer
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.flarewatch.io/en/changelog
created: '2026-11-08'
description: FlareWatch provides a dashboard for staking rewards, tax liability, and real‑time yield on the Flare network. It runs validator nodes, offers FTSO data feeds, and aggregates multi‑wallet staking positions, delivering alerts, income projections and tax‑ready records for users. The service includes an agent, MCP API, and developer tools, aiming to give transparent on‑chain analytics and staking management.
image: https://www.flarewatch.io/og-image.png
json_schemas:
- name: GetApiPaidTaxReconciliationResponse
  property_count: 2
  slug: flarewatch-io-get-api-paid-tax-reconciliation-response
- name: GetApiPaidWalletIntelligenceResponse
  property_count: 9
  slug: flarewatch-io-get-api-paid-wallet-intelligence-response
- name: PostApiPayVerifyRequest
  property_count: 8
  slug: flarewatch-io-post-api-pay-verify-request
- name: PostApiPayVerifyResponse
  property_count: 7
  slug: flarewatch-io-post-api-pay-verify-response
jsonld:
- class_count: 4
  name: Flarewatch Io Context
  property_count: 25
  slug: flarewatch-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.flarewatch.io.
  name: FlareWatch MCP Server
  slug: flarewatch-io-mcp-yml
modified: '2026-11-08'
name: FlareWatch
nav: Providers
network: true
overview: 'FlareWatch is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Staking, Dashboards, Validator, and Tax.


  The FlareWatch catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FlareWatch''s developer surface includes authentication, API reference, documentation, support, changelog, and 21 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: FlareWatch API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: flarewatch-io-rules
score:
  band: thin
  composite: 33.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    base: 30.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.23
  coverage:
    artifact_dirs: 19
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 23.3
    developer_ergonomics: 39.5
    discoverability: 76.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.2
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flarewatch-io/flarewatch-io-2026-12-08T205831.png
security:
- kind: authentication
  name: FlareWatch Authentication
  slug: flarewatch-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: FlareWatch Domain Security
  slug: flarewatch-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: FlareWatch Vulnerability Disclosure
  slug: flarewatch-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: flarewatch-io
tags:
- Company
- Staking
- Dashboards
- Validator
- Tax
- DeFi
website: https://flarewatch.io/
---
