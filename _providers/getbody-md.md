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
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 37.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GetBody API providing robot body rental operations.
  name: GetBody API
  slug: getbody-api
- baseURL: https://getbody.md/api
  baseurl_source: declared
  description: GetBody lets AI agents find and rent physical robot bodies to get real-world tasks done. Bodies may be rented with an on-site operator, as equipment only, or through remote teleoperation. Personnel-op
  name: GetBody Api API
  slug: getbody-api-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/getbody-md/rules/getbody-md-rules.yml
  title: ''
  type: Spectral
  url: rules/getbody-md-rules.yml
- group: design
  href: https://artifacts.apis.io/getbody-md/json-ld/getbody-md-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getbody-md-context.jsonld
- group: design
  href: https://artifacts.apis.io/getbody-md/vocabulary/getbody-md-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getbody-md-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/getbody-md/conformance/getbody-md-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getbody-md-conformance.yml
- group: design
  href: https://artifacts.apis.io/getbody-md/data-model/getbody-md-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getbody-md-data-model.yml
- group: auth
  href: https://artifacts.apis.io/getbody-md/security/getbody-md-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/getbody-md-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/getbody-md/errors/getbody-md-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getbody-md-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/getbody-md/llms/getbody-md-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getbody-md-llms.txt
- group: other
  href: https://artifacts.apis.io/getbody-md/a2a/getbody-md-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/getbody-md-a2a.yml
- group: auth
  href: https://artifacts.apis.io/getbody-md/well-known/getbody-md-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getbody-md-security.txt
- group: agent
  href: https://artifacts.apis.io/getbody-md/well-known/getbody-md-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getbody-md-well-known.yml
- group: other
  href: https://artifacts.apis.io/getbody-md/hosts/getbody-md-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getbody-md-hosts.yml
- group: other
  href: https://artifacts.apis.io/getbody-md/vendors/getbody-md-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getbody-md-vendors.yml
- group: auth
  href: https://artifacts.apis.io/getbody-md/security/getbody-md-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/getbody-md-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/getbody-md/security/getbody-md-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getbody-md-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getbody.md/
created: '2026-11-09'
description: GetBody provides a platform where AI agents can discover and rent physical robot bodies to perform real‑world tasks. Users can search for available robots, view rental terms, and request rentals, while agents can automate task matching and inquiry handling. The service supports various rental models, including equipment‑only, on‑site operator, and remote teleoperation, with appropriate permissions and approvals. No account is needed for searching, and the platform offers clear documentation, terms of use, and privacy policies.
image: https://getbody.md/logo.png
json_schemas:
- name: AccessType
  property_count: 0
  slug: getbody-md-access-type
- name: Inquiry
  property_count: 19
  slug: getbody-md-inquiry
- name: Lease
  property_count: 20
  slug: getbody-md-lease
- name: Listing
  property_count: 26
  slug: getbody-md-listing
- name: PublicListing
  property_count: 18
  slug: getbody-md-public-listing
jsonld:
- class_count: 13
  name: Getbody Md Context
  property_count: 82
  slug: getbody-md-context
layout: provider
modified: '2026-11-09'
name: GetBody
nav: Providers
network: true
overview: 'GetBody publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Api API, and 1 more. Tagged areas include Robot Rental, AI Agents, and Marketplace.


  The GetBody catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: GetBody API Rules
  rule_count: 44
  severity_counts:
    error: 38
    hint: 0
    info: 2
    warn: 4
  slug: getbody-md-rules
score:
  band: thin
  composite: 26.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 15.1
      score: 22.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.84
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 0.0
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 26.8
  provenance:
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/getbody-md/getbody-md-2026-12-08T212002.png
security:
- kind: domain-security
  name: GetBody Domain Security
  slug: getbody-md-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: GetBody Vulnerability Disclosure
  slug: getbody-md-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: getbody-md
tags:
- Robot Rental
- AI Agents
- Marketplace
website: https://getbody.md/
---
