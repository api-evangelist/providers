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
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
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
  score: 30.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: SITEBORNE Network Agentic Access
  operation_count: 14
  slug: siteborne-net-agentic-access
  summary_line: 14 operations · 8 acting
api_count: 1
apis:
- baseURL: https://utility.siteborne.net
  baseurl_source: declared
  description: The Benchmarks API from SITEBORNE Network — 1 operation(s) for benchmarks.
  name: SITEBORNE Network Benchmarks API
  slug: siteborne-net-benchmarks-api
- baseURL: https://utility.siteborne.net
  baseurl_source: declared
  description: The Catalog API from SITEBORNE Network — 1 operation(s) for catalog.
  name: SITEBORNE Network Catalog API
  slug: siteborne-net-catalog-api
- baseURL: https://utility.siteborne.net
  baseurl_source: declared
  description: The Health API from SITEBORNE Network — 1 operation(s) for health.
  name: SITEBORNE Network Health API
  slug: siteborne-net-health-api
- baseURL: https://utility.siteborne.net
  baseurl_source: declared
  description: The paid-services API from SITEBORNE Network — 4 operation(s) for paid-services.
  name: SITEBORNE Network Paid Services API
  slug: siteborne-net-paid-services-api
- baseURL: https://utility.siteborne.net
  baseurl_source: declared
  description: The Ready API from SITEBORNE Network — 1 operation(s) for ready.
  name: SITEBORNE Network Ready API
  slug: siteborne-net-ready-api
- baseURL: https://utility.siteborne.net
  baseurl_source: declared
  description: The release-3-candidate-services API from SITEBORNE Network — 4 operation(s) for release-3-candidate-services.
  name: SITEBORNE Network Release 3 Candidate Services API
  slug: siteborne-net-release-3-candidate-services-api
- baseURL: https://utility.siteborne.net
  baseurl_source: declared
  description: The Schemas API from SITEBORNE Network — 1 operation(s) for schemas.
  name: SITEBORNE Network Schemas API
  slug: siteborne-net-schemas-api
- baseURL: https://utility.siteborne.net
  baseurl_source: declared
  description: The Services API from SITEBORNE Network — 1 operation(s) for services.
  name: SITEBORNE Network Services API
  slug: siteborne-net-services-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/siteborne-net/agentic-access/siteborne-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/siteborne-net-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/siteborne-net/rules/siteborne-net-rules.yml
  title: ''
  type: Spectral
  url: rules/siteborne-net-rules.yml
- group: design
  href: https://artifacts.apis.io/siteborne-net/json-ld/siteborne-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/siteborne-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/siteborne-net/vocabulary/siteborne-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/siteborne-net-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/siteborne-net/data-model/siteborne-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/siteborne-net-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://siteborne.com/security
- group: design
  href: https://artifacts.apis.io/siteborne-net/errors/siteborne-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/siteborne-net-problem-types.yml
- group: design
  href: https://artifacts.apis.io/siteborne-net/conformance/siteborne-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/siteborne-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/siteborne-net/llms/siteborne-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/siteborne-net-llms.txt
- group: other
  href: https://artifacts.apis.io/siteborne-net/a2a/siteborne-net-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/siteborne-net-a2a.yml
- group: auth
  href: https://artifacts.apis.io/siteborne-net/well-known/siteborne-net-utility-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/siteborne-net-utility-security.txt
- group: auth
  href: https://artifacts.apis.io/siteborne-net/well-known/siteborne-net-siteborne-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/siteborne-net-siteborne-security.txt
- group: auth
  href: https://artifacts.apis.io/siteborne-net/well-known/siteborne-net-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/siteborne-net-security.txt
- group: agent
  href: https://artifacts.apis.io/siteborne-net/well-known/siteborne-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/siteborne-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/siteborne-net/hosts/siteborne-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/siteborne-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/siteborne-net/vendors/siteborne-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/siteborne-net-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://siteborne.net/developers
- group: auth
  href: https://artifacts.apis.io/siteborne-net/security/siteborne-net-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/siteborne-net-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/siteborne-net/security/siteborne-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/siteborne-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://siteborne.net/
- group: docs
  title: ''
  type: Documentation
  url: https://siteborne.net/docs.html
- group: start
  title: ''
  type: DeveloperPortal
  url: https://siteborne.net/developers.html
- group: commercial
  title: ''
  type: Pricing
  url: https://siteborne.com/pricing.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://siteborne.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://siteborne.com/privacy.html
created: '2026-11-25'
description: SITEBORNE Network provides a developer and machine‑truth surface for the SITEBORNE Utility Network. It publishes contracts, schemas, and documentation for autonomous systems, offering a unified semantic system that aggregates releases, machine manifests, and discovery metadata. The platform does not execute services itself but links to runtime execution, quotes, and settlement at utility.siteborne.net, serving as a public hub for developers to access API specifications, status, pricing, and trust information.
image: https://siteborne.com/assets/siteborne-social-card.png
jsonld:
- class_count: 17
  name: Siteborne Net Context
  property_count: 92
  slug: siteborne-net-context
layout: provider
modified: '2026-11-25'
name: SITEBORNE Network
nav: Providers
network: true
overview: 'SITEBORNE Network publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Benchmarks API, Catalog API, Health API, and 5 more. Tagged areas include Contracts, Schema, Documentation, Autonomous Systems, and Developer Platform.


  The SITEBORNE Network catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SITEBORNE Network''s developer surface includes API reference, documentation, pricing, and 22 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: SITEBORNE Network API Rules
  rule_count: 52
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 1
  slug: siteborne-net-rules
score:
  band: thin
  composite: 38.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.4
  coverage:
    artifact_dirs: 19
    catalog_earned: 48.8
    catalog_earned_first_party: 0.0
    catalog_gap: 66.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 35.6
    contract_quality: 58.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: SITEBORNE Network Domain Security
  slug: siteborne-net-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: SITEBORNE Network Vulnerability Disclosure
  slug: siteborne-net-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: siteborne-net
tags:
- Contracts
- Schema
- Documentation
- Autonomous Systems
- Developer Platform
- Networks
- Machine-Discovery
website: https://siteborne.net/
---
