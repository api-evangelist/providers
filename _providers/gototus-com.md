---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Provides data services such as email validation, IP intelligence, geospatial POI, DNS lookups, and more as documented in the reference guide.
  name: GoTotus Shield API
  slug: gototus-shield-api
- baseURL: https://api.totus.cloud
  baseurl_source: declared
  description: GoTotus Shield API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-11); not the provider's own document.
  name: GoTotus Shield API
  slug: gototus-com-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/gototus-com/plans/gototus-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gototus-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gototus-com/rules/gototus-com-rules.yml
  title: ''
  type: Spectral
  url: rules/gototus-com-rules.yml
- group: design
  href: https://artifacts.apis.io/gototus-com/json-ld/gototus-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gototus-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/gototus-com/vocabulary/gototus-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gototus-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gototus-com/data-model/gototus-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gototus-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/gototus-com/authentication/gototus-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gototus-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/gototus-com/conformance/gototus-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gototus-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gototus-com/llms/gototus-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gototus-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/gototus-com/well-known/gototus-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gototus-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/gototus-com/hosts/gototus-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gototus-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/gototus-com/vendors/gototus-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gototus-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gototus.com/terms-of-service
- group: start
  title: ''
  type: Sandbox
  url: https://gototus.com/console
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gototus.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.gototus.com/docs/validate/email/pricing
- group: start
  title: ''
  type: Login
  url: https://gototus.com/sign-in
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoTotus
- group: company
  title: ''
  type: Blog
  url: https://gototus.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.gototus.com/docs/reference/intro
- group: auth
  href: https://artifacts.apis.io/gototus-com/security/gototus-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gototus-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gototus.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gototus.com/docs/shield/quickstart
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://gototus.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-10'
description: GoTotus Shield provides real‑world data services for autonomous AI agents, offering hosted Model Context Protocol (MCP) tools and high‑speed REST APIs. Their platform delivers email validation, IP intelligence, geospatial points of interest, DNS lookups, and more, all with deterministic, read‑only hints and zero‑credit‑card sign‑up. Agents can connect via MCP or REST endpoints to eliminate hallucinations and access verified ground‑truth information at scale.
json_schemas:
- name: DeleteRefDnsZoneZoneRecordRecordidResponse
  property_count: 2
  slug: gototus-com-delete-ref-dns-zone-zone-record-recordid-response
- name: GetRefGeoPoiResponse
  property_count: 1
  slug: gototus-com-get-ref-geo-poi-response
- name: PostMcpRequest
  property_count: 3
  slug: gototus-com-post-mcp-request
- name: PostRefDnsZoneZoneRecordResponse
  property_count: 3
  slug: gototus-com-post-ref-dns-zone-zone-record-response
- name: PostShieldSignupRequest
  property_count: 7
  slug: gototus-com-post-shield-signup-request
- name: PostShieldSignupResponse
  property_count: 4
  slug: gototus-com-post-shield-signup-response
jsonld:
- class_count: 8
  name: Gototus Com Context
  property_count: 15
  slug: gototus-com-context
layout: provider
modified: '2026-12-10'
name: GoTotus Shield
nav: Providers
network: true
overview: 'GoTotus Shield is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Data, MCP, and REST.


  The GoTotus Shield catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GoTotus Shield''s developer surface includes authentication, sandbox, pricing, engineering blog, API reference, documentation, and 16 more developer resources.'
plans:
- name: GoTotus Shield Plans Pricing
  plan_count: 9
  slug: gototus-com-plans-pricing
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: GoTotus Shield API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: gototus-com-rules
score:
  band: thin
  composite: 37.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 15.1
      score: 20.5
      weight: 0.15
    base: 36.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.15
  coverage:
    artifact_dirs: 20
    catalog_earned: 67.8
    catalog_earned_first_party: 12.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 37.2
    discoverability: 60.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.1
  provenance:
    conformance: derived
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
    score: 20.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: GoTotus Shield Authentication
  slug: gototus-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: GoTotus Shield Domain Security
  slug: gototus-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: gototus-com
tags:
- Company
- Artificial Intelligence
- Data
- MCP
- REST
website: https://gototus.com
---
