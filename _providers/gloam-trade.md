---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 17.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Gloam provides private money solutions on public blockchains via its API. Documentation is available at the developer portal.
  name: Gloam API
  slug: gloam-api
- baseURL: https://gloam.trade
  baseurl_source: declared
  description: 'Gloam API as documented publicly: 16 operations. Contract generated from the documentation by API Evangelist (2026-11-10); not the provider''s own document.'
  name: Gloam API
  slug: gloam-trade-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/gloam-trade/capabilities/gloam-trade-capability-edges.yml
  title: Gloam Business Capability Map
  type: CapabilityMap
  url: capabilities/gloam-trade-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/gloam-trade/rules/gloam-trade-rules.yml
  title: ''
  type: Spectral
  url: rules/gloam-trade-rules.yml
- group: design
  href: https://artifacts.apis.io/gloam-trade/json-ld/gloam-trade-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gloam-trade-context.jsonld
- group: design
  href: https://artifacts.apis.io/gloam-trade/vocabulary/gloam-trade-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gloam-trade-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gloam-trade/data-model/gloam-trade-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gloam-trade-data-model.yml
- group: design
  href: https://artifacts.apis.io/gloam-trade/conformance/gloam-trade-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gloam-trade-conformance.yml
- group: auth
  href: https://artifacts.apis.io/gloam-trade/well-known/gloam-trade-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gloam-trade-www-security.txt
- group: auth
  href: https://artifacts.apis.io/gloam-trade/well-known/gloam-trade-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gloam-trade-security.txt
- group: agent
  href: https://artifacts.apis.io/gloam-trade/well-known/gloam-trade-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gloam-trade-well-known.yml
- group: other
  href: https://artifacts.apis.io/gloam-trade/hosts/gloam-trade-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gloam-trade-hosts.yml
- group: other
  href: https://artifacts.apis.io/gloam-trade/vendors/gloam-trade-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gloam-trade-vendors.yml
- group: build
  href: https://artifacts.apis.io/gloam-trade/packages/gloam-trade-packages.yml
  title: ''
  type: Packages
  url: packages/gloam-trade-packages.yml
- group: auth
  href: https://artifacts.apis.io/gloam-trade/security/gloam-trade-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gloam-trade-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gloam-trade/security/gloam-trade-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gloam-trade-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gloam.trade/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.gloam.trade/sdk
- group: docs
  title: ''
  type: Documentation
  url: https://www.gloam.trade/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.gloam.trade/docs/sdk/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://www.gloam.trade/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.gloam.trade/blog/live-on-tempo
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gloamtrade/gloam
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gloam.trade/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gloam.trade/terms
- group: auth
  title: ''
  type: Security
  url: https://www.gloam.trade/security
- group: build
  title: ''
  type: SDKs
  url: https://www.gloam.trade/sdk
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/gloamtrade/gloam-plugins
coverage:
  checked: '2026-11-10'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the API host or documentation sites.
  evidence:
  - status: 404
    url: https://api.gloam.trade/openapi.json
  - status: 404
    url: https://api.gloam.trade/openapi.yaml
  - status: 404
    url: https://api.gloam.trade/v1/openapi.json
  - status: 404
    url: https://api.gloam.trade/api-docs
  - status: 404
    url: https://api.gloam.trade/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: Gloam provides private money solutions on public blockchains, enabling confidential payments, payroll, and agent-based transactions without exposing amounts on chain. The platform offers SDKs, APIs, and tools for developers to integrate private stablecoin transfers, payroll processing, and custom agent logic, supporting multiple chains like Elysium, Hyperliquid L2, and others. It emphasizes user‑controlled keys, no admin withdrawals, and on‑chain settlement with off‑chain privacy.
image: https://www.gloam.trade/opengraph-image?7a64b70dcb96fc4e
json_schemas:
- name: GetApiV1Response
  property_count: 4
  slug: gloam-trade-get-api-v1-response
- name: GetApiV1StatsResponse
  property_count: 4
  slug: gloam-trade-get-api-v1-stats-response
- name: PostApiPartnersAttributeResponse
  property_count: 4
  slug: gloam-trade-post-api-partners-attribute-response
- name: PostApiPartnersRegisterRequest
  property_count: 5
  slug: gloam-trade-post-api-partners-register-request
- name: PostApiV1RelayRequest
  property_count: 6
  slug: gloam-trade-post-api-v1-relay-request
- name: PostApiV1SwapsQuoteResponse
  property_count: 3
  slug: gloam-trade-post-api-v1-swaps-quote-response
jsonld:
- class_count: 18
  name: Gloam Trade Context
  property_count: 32
  slug: gloam-trade-context
layout: provider
modified: '2026-11-10'
name: Gloam
nav: Providers
network: true
overview: 'Gloam is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Blockchain, Payments, and Privacy.


  The Gloam catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Gloam''s developer surface includes documentation, API reference, getting-started guide, engineering blog, and 22 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Gloam API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: gloam-trade-rules
score:
  band: thin
  composite: 33.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.7
      facet: regulatory
      mean: 19.5
      score: 24.2
      weight: 0.15
    base: 32.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.18
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 52.8
    discoverability: 67.9
    operational_transparency: 14.3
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
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 24.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gloam-trade/gloam-trade-2026-12-08T212502.png
security:
- kind: domain-security
  name: Gloam Domain Security
  slug: gloam-trade-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Gloam Vulnerability Disclosure
  slug: gloam-trade-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: gloam-trade
tags:
- Company
- Finance
- Blockchain
- Payments
- Privacy
website: https://gloam.trade/
---
