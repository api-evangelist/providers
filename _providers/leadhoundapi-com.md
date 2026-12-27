---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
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
    cli: three_quarters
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
    operation_distinctiveness: false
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
  score: 32.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.leadhoundapi.com
  baseurl_source: declared
  description: 'LeadHound API as documented publicly: 7 operations. Contract generated from the documentation by API Evangelist (2026-11-15); not the provider''s own document.'
  name: LeadHound API
  slug: leadhoundapi-com-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/leadhoundapi-com/capabilities/leadhoundapi-com-capability-edges.yml
  title: LeadHound Business Capability Map
  type: CapabilityMap
  url: capabilities/leadhoundapi-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/leadhoundapi-com/rules/leadhoundapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/leadhoundapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/leadhoundapi-com/json-ld/leadhoundapi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/leadhoundapi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/leadhoundapi-com/vocabulary/leadhoundapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/leadhoundapi-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/leadhoundapi-com/data-model/leadhoundapi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/leadhoundapi-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/leadhoundapi-com/cli/leadhoundapi-com-cli.yml
  title: ''
  type: CLI
  url: cli/leadhoundapi-com-cli.yml
- group: design
  href: https://artifacts.apis.io/leadhoundapi-com/conformance/leadhoundapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/leadhoundapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/leadhoundapi-com/llms/leadhoundapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leadhoundapi-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/leadhoundapi-com/well-known/leadhoundapi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/leadhoundapi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/leadhoundapi-com/hosts/leadhoundapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/leadhoundapi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/leadhoundapi-com/vendors/leadhoundapi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/leadhoundapi-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://api.leadhoundapi.com/dashboard/login
- group: auth
  href: https://artifacts.apis.io/leadhoundapi-com/security/leadhoundapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leadhoundapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://leadhoundapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://leadhoundapi.com/lead-generation-api
- group: docs
  title: ''
  type: APIReference
  url: https://api.leadhoundapi.com/mcp
- group: commercial
  title: ''
  type: TermsOfService
  url: https://leadhoundapi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://leadhoundapi.com/privacy
coverage:
  checked: '2026-11-15'
  detail: The provider's documentation pages exist but no OpenAPI, GraphQL, AsyncAPI, or other machine‑readable contract is published.
  evidence:
  - status: 401
    url: https://api.leadhoundapi.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: LeadHound provides an AI‑powered lead generation platform that scans public review data and other signals to identify local businesses losing customers. By aggregating evidence such as missed calls, low ratings, and missing contact information, it delivers ready‑to‑use outreach scripts for sales teams. The service offers tiered pricing, a no‑code integration, and an MCP interface for automated workflows, targeting over 70 trades including dentists, lawyers, realtors, and insurers.
image: https://leadhoundapi.com/og-image.png
json_schemas:
- name: GetV1MarketsMarketkeyLeadsResponse
  property_count: 6
  slug: leadhoundapi-com-get-v1-markets-marketkey-leads-response
- name: PostV1LeadsRequest
  property_count: 2
  slug: leadhoundapi-com-post-v1-leads-request
- name: PostV1MarketsMarketkeyLeadsUpdateRequest
  property_count: 4
  slug: leadhoundapi-com-post-v1-markets-marketkey-leads-update-request
- name: PostV1MarketsMarketkeyLeadsUpdateResponse
  property_count: 6
  slug: leadhoundapi-com-post-v1-markets-marketkey-leads-update-response
jsonld:
- class_count: 4
  name: Leadhoundapi Com Context
  property_count: 13
  slug: leadhoundapi-com-context
layout: provider
modified: '2026-11-15'
name: LeadHound
nav: Providers
network: true
overview: 'LeadHound is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Lead Generation, Artificial Intelligence, Sales Automation, Local Business, and Marketing.


  The LeadHound catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LeadHound''s developer surface includes CLI, documentation, API reference, and 15 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: LeadHound API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: leadhoundapi-com-rules
score:
  band: thin
  composite: 27.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 27.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.49
  coverage:
    artifact_dirs: 20
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 25.6
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 27.5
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/leadhoundapi-com/leadhoundapi-com-2026-12-08T224125.png
security:
- kind: domain-security
  name: LeadHound Domain Security
  slug: leadhoundapi-com-domain-security
  summary_line: TLSv1.3
slug: leadhoundapi-com
tags:
- Lead Generation
- Artificial Intelligence
- Sales Automation
- Local Business
- Marketing
website: https://leadhoundapi.com/
---
