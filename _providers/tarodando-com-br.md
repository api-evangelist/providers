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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Tá Rodando monitoring service, documented at the Docs page.
  name: Tarodando API
  slug: tarodando-api
- baseURL: https://tarodando.com.br
  baseurl_source: declared
  description: Tá Rodando API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: Tá Rodando API
  slug: tarodando-com-br-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/tarodando-com-br/capabilities/tarodando-com-br-capability-edges.yml
  title: Tá Rodando Business Capability Map
  type: CapabilityMap
  url: capabilities/tarodando-com-br-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/tarodando-com-br/rules/tarodando-com-br-rules.yml
  title: ''
  type: Spectral
  url: rules/tarodando-com-br-rules.yml
- group: design
  href: https://artifacts.apis.io/tarodando-com-br/json-ld/tarodando-com-br-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tarodando-com-br-context.jsonld
- group: design
  href: https://artifacts.apis.io/tarodando-com-br/vocabulary/tarodando-com-br-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tarodando-com-br-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tarodando-com-br/data-model/tarodando-com-br-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tarodando-com-br-data-model.yml
- group: design
  href: https://artifacts.apis.io/tarodando-com-br/conformance/tarodando-com-br-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tarodando-com-br-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tarodando-com-br/llms/tarodando-com-br-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tarodando-com-br-llms.txt
- group: agent
  href: https://artifacts.apis.io/tarodando-com-br/well-known/tarodando-com-br-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tarodando-com-br-well-known.yml
- group: other
  href: https://artifacts.apis.io/tarodando-com-br/hosts/tarodando-com-br-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tarodando-com-br-hosts.yml
- group: other
  href: https://artifacts.apis.io/tarodando-com-br/vendors/tarodando-com-br-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tarodando-com-br-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tarodando.com.br/privacidade
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tarodando
- group: docs
  title: ''
  type: Documentation
  url: https://tarodando.com.br/docs
- group: company
  title: ''
  type: Blog
  url: https://tarodando.com.br/blog
- group: auth
  href: https://artifacts.apis.io/tarodando-com-br/security/tarodando-com-br-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tarodando-com-br-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tarodando.com.br/
coverage:
  checked: '2026-11-26'
  detail: Documentation exists but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec was found.
  evidence:
  - status: 404
    url: https://tarodando.com.br/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Tá Rodando provides free website monitoring with alerts via Telegram, Slack, Discord, Google Chat or email, plus a status page in Portuguese. Users can add URLs to watch, receive instant notifications when a site goes down, and view uptime history on a public status page. The service offers a free tier with unlimited monitors and a paid Pro plan with additional features.
image: https://tarodando.com.br/opengraph-image
json_schemas:
- name: GetApiV1MonitorsCm9X1A2B3C4D5E6F7G8H9I0J1Response
  property_count: 3
  slug: tarodando-com-br-get-api-v1-monitors-cm9-x1-a2-b3-c4-d5-e6-f7-g8-h9-i0-j1-response
- name: GetApiV1MonitorsResponse
  property_count: 1
  slug: tarodando-com-br-get-api-v1-monitors-response
- name: PatchApiV1MonitorsCm9X1A2B3C4D5E6F7G8H9I0J1Response
  property_count: 1
  slug: tarodando-com-br-patch-api-v1-monitors-cm9-x1-a2-b3-c4-d5-e6-f7-g8-h9-i0-j1-response
- name: PostApiV1MonitorsResponse
  property_count: 1
  slug: tarodando-com-br-post-api-v1-monitors-response
- name: PostMonitorsRequest
  property_count: 6
  slug: tarodando-com-br-post-monitors-request
- name: PostMonitorsResponse
  property_count: 15
  slug: tarodando-com-br-post-monitors-response
jsonld:
- class_count: 32
  name: Tarodando Com Br Context
  property_count: 51
  slug: tarodando-com-br-context
layout: provider
modified: '2026-11-26'
name: Tá Rodando
nav: Providers
network: true
overview: 'Tá Rodando is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  The Tá Rodando catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tá Rodando''s developer surface includes documentation, engineering blog, and 14 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Tá Rodando API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: tarodando-com-br-rules
score:
  band: emerging
  composite: 20.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    base: 20.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.36
  coverage:
    artifact_dirs: 20
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.4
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
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tá Rodando Domain Security
  slug: tarodando-com-br-domain-security
  summary_line: TLSv1.3 · HSTS
slug: tarodando-com-br
tags:
- Company
website: https://tarodando.com.br/
---
