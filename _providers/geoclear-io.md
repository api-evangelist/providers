---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 29.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: GeoClear Agentic Access
  operation_count: 21
  slug: geoclear-io-agentic-access
  summary_line: 21 operations · 3 acting
api_count: 2
apis:
- baseURL: https://geoclear.io
  baseurl_source: declared
  description: API key management and usage
  name: GeoClear Account API
  slug: geoclear-io-account-api
- baseURL: https://geoclear.io
  baseurl_source: declared
  description: Address verification, autocomplete, bulk, and proximity
  name: GeoClear Address API
  slug: geoclear-io-address-api
- baseURL: https://geoclear.io
  baseurl_source: declared
  description: Census tract, NFIP-aligned flood-zone, and point enrichment
  name: GeoClear Enrichment API
  slug: geoclear-io-enrichment-api
- baseURL: https://geoclear.io
  baseurl_source: declared
  description: ZIP, state, county, and city lookups
  name: GeoClear Geography API
  slug: geoclear-io-geography-api
- baseURL: https://geoclear.io
  baseurl_source: declared
  description: Health and coverage statistics
  name: GeoClear Status API
  slug: geoclear-io-status-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/geoclear-io/capabilities/geoclear-io-capability-edges.yml
  title: GeoClear Business Capability Map
  type: CapabilityMap
  url: capabilities/geoclear-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/geoclear-io/agentic-access/geoclear-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/geoclear-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/geoclear-io/rules/geoclear-io-rules.yml
  title: ''
  type: Spectral
  url: rules/geoclear-io-rules.yml
- group: design
  href: https://artifacts.apis.io/geoclear-io/json-ld/geoclear-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/geoclear-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/geoclear-io/vocabulary/geoclear-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/geoclear-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/geoclear-io/data-model/geoclear-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/geoclear-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/geoclear-io/errors/geoclear-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/geoclear-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/geoclear-io/conformance/geoclear-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/geoclear-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/geoclear-io/llms/geoclear-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/geoclear-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/geoclear-io/well-known/geoclear-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/geoclear-io-security.txt
- group: auth
  href: https://artifacts.apis.io/geoclear-io/well-known/geoclear-io-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/geoclear-io-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/geoclear-io/well-known/geoclear-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/geoclear-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/geoclear-io/hosts/geoclear-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/geoclear-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/geoclear-io/vendors/geoclear-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/geoclear-io-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://geoclear.io/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://geoclear.io/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://geoclear.io/status
- group: auth
  title: ''
  type: Security
  url: https://geoclear.io/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://geoclear.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://dev.geoclear.io/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://geoclear.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://dev.geoclear.io/
- group: docs
  title: ''
  type: APIReference
  url: https://geoclear.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/geoclear-io/authentication/geoclear-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/geoclear-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/geoclear-io/security/geoclear-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/geoclear-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/geoclear-io/security/geoclear-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/geoclear-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://geoclear.io/
created: '2026-11-09'
description: GeoClear provides verifiable control for AI actions, issuing policy‑bound authorizations and denial records so critical systems can accept, hold, reject or escalate AI‑initiated actions before they proceed. Licensed to enterprises and deployable in private cloud environments, GeoClear aims to bring transparency and safety to autonomous AI operations across industries.
image: https://geoclear.io/favicon.svg
json_schemas:
- name: Address
  property_count: 24
  slug: geoclear-io-address
- name: EnrichmentResult
  property_count: 3
  slug: geoclear-io-enrichment-result
jsonld:
- class_count: 3
  name: Geoclear Io Context
  property_count: 29
  slug: geoclear-io-context
layout: provider
modified: '2026-11-09'
name: GeoClear
nav: Providers
network: true
overview: 'GeoClear publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Account API, Address API, Enrichment API, and 2 more. Tagged areas include Artificial Intelligence, Security, Governance, Cloud, and Enterprise.


  The GeoClear catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GeoClear''s developer surface includes pricing, documentation, API reference, authentication, and 23 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: GeoClear API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: geoclear-io-rules
score:
  band: developing
  composite: 46.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.15
  coverage:
    artifact_dirs: 21
    catalog_earned: 56.2
    catalog_earned_first_party: 0.0
    catalog_gap: 58.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 35.6
    contract_quality: 62.6
    developer_ergonomics: 37.2
    discoverability: 73.2
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.2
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/geoclear-io/geoclear-io-2026-12-08T211751.png
security:
- kind: authentication
  name: GeoClear Authentication
  slug: geoclear-io-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: GeoClear Domain Security
  slug: geoclear-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: GeoClear Vulnerability Disclosure
  slug: geoclear-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: geoclear-io
tags:
- Artificial Intelligence
- Security
- Governance
- Cloud
- Enterprise
- Company
website: https://geoclear.io/
---
