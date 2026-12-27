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
    agent_card: flavored
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Developers portal for Eshares providing tokenized equity infrastructure APIs.
  name: Eshares API
  slug: eshares-api-2
- baseURL: https://www.eshares.com
  baseurl_source: declared
  description: Eshares API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-01); not the provider's own document.
  name: Eshares API
  slug: eshares-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/eshares/capabilities/eshares-capability-edges.yml
  title: Eshares Business Capability Map
  type: CapabilityMap
  url: capabilities/eshares-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/eshares/rules/eshares-rules.yml
  title: ''
  type: Spectral
  url: rules/eshares-rules.yml
- group: design
  href: https://artifacts.apis.io/eshares/json-ld/eshares-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/eshares-context.jsonld
- group: design
  href: https://artifacts.apis.io/eshares/vocabulary/eshares-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/eshares-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/eshares/data-model/eshares-data-model.yml
  title: ''
  type: DataModel
  url: data-model/eshares-data-model.yml
- group: design
  href: https://artifacts.apis.io/eshares/conformance/eshares-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eshares-conformance.yml
- group: other
  href: https://artifacts.apis.io/eshares/a2a/eshares-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/eshares-a2a.yml
- group: other
  href: https://artifacts.apis.io/eshares/hosts/eshares-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eshares-hosts.yml
- group: other
  href: https://artifacts.apis.io/eshares/vendors/eshares-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eshares-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.eshares.com/terms
- group: auth
  title: ''
  type: Security
  url: https://www.eshares.com/resources/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.eshares.com/privacy
- group: start
  title: ''
  type: Login
  url: https://www.eshares.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/eshares
- group: docs
  title: ''
  type: Documentation
  url: https://www.eshares.com/developers/documentation
- group: start
  title: ''
  type: DeveloperPortal
  url: https://eshares.com/developers
- group: company
  title: ''
  type: Blog
  url: https://blog.eshares.com/
- group: auth
  href: https://artifacts.apis.io/eshares/security/eshares-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eshares-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.eshares.com
coverage:
  checked: '2026-12-01'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://www.eshares.com/developers/documentation
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: eShares provides on‑chain equity infrastructure, enabling companies to tokenize ownership, manage cap tables, and trade tokenized equity via smart contracts. Built on blockchain and powered by AgentDAO, the platform offers transparency, compliance automation, and real‑time liquidity across Base and BNB Chain. It serves startups, enterprises, investors, and law firms with tools for token issuance, vesting schedules, and regulatory monitoring.
image: https://cdn.vnoc.com/eshares/desc-token-esh-1.png
json_schemas:
- name: GetApiEquityResponse
  property_count: 2
  slug: eshares-get-api-equity-response
- name: GetApiGetpierevenueResponse
  property_count: 2
  slug: eshares-get-api-getpierevenue-response
- name: GetApiGetshareResponse
  property_count: 2
  slug: eshares-get-api-getshare-response
- name: GetApiV1DomainsIdEquityResponse
  property_count: 2
  slug: eshares-get-api-v1-domains-id-equity-response
- name: GetApiV1DomainsResponse
  property_count: 2
  slug: eshares-get-api-v1-domains-response
- name: GetApiV1GovernanceProposalsIdResponse
  property_count: 2
  slug: eshares-get-api-v1-governance-proposals-id-response
jsonld:
- class_count: 9
  name: Eshares Context
  property_count: 2
  slug: eshares-context
layout: provider
modified: '2026-12-01'
name: Eshares
nav: Providers
network: true
overview: 'Eshares is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Blockchain, Equity, and Tokenization.


  The Eshares catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Eshares'' developer surface includes documentation, engineering blog, and 17 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Eshares API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: eshares-rules
score:
  band: thin
  composite: 28.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 27.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.78
  coverage:
    artifact_dirs: 19
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 35.6
    contract_quality: 25.4
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.8
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Eshares Domain Security
  slug: eshares-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: eshares
tags:
- Company
- Fintech
- Blockchain
- Equity
- Tokenization
website: https://www.eshares.com
---
