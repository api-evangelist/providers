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
    agent_skills: false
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
    event_surface_described: verified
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.cardinalgray.com
  baseurl_source: declared
  description: Cardinal Gray API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-13); not the provider's own document.
  name: Cardinal Gray API
  slug: cardinal-gray-api
artifact_total: 11
asyncapis:
- description: ''
  name: Cardinal Gray Webhooks
  slug: cardinal-gray-webhooks
common:
- group: design
  href: https://artifacts.apis.io/cardinal-gray/rules/cardinal-gray-rules.yml
  title: ''
  type: Spectral
  url: rules/cardinal-gray-rules.yml
- group: design
  href: https://artifacts.apis.io/cardinal-gray/json-ld/cardinal-gray-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cardinal-gray-context.jsonld
- group: design
  href: https://artifacts.apis.io/cardinal-gray/vocabulary/cardinal-gray-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cardinal-gray-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cardinal-gray/asyncapi/cardinal-gray-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cardinal-gray-webhooks.yml
- group: design
  href: https://artifacts.apis.io/cardinal-gray/data-model/cardinal-gray-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cardinal-gray-data-model.yml
- group: operate
  href: https://artifacts.apis.io/cardinal-gray/changelog/cardinal-gray-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cardinal-gray-changelog.yml
- group: design
  href: https://artifacts.apis.io/cardinal-gray/conformance/cardinal-gray-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cardinal-gray-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cardinal-gray/llms/cardinal-gray-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cardinal-gray-llms.txt
- group: other
  href: https://artifacts.apis.io/cardinal-gray/a2a/cardinal-gray-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/cardinal-gray-a2a.yml
- group: agent
  href: https://artifacts.apis.io/cardinal-gray/well-known/cardinal-gray-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cardinal-gray-well-known.yml
- group: other
  href: https://artifacts.apis.io/cardinal-gray/hosts/cardinal-gray-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cardinal-gray-hosts.yml
- group: other
  href: https://artifacts.apis.io/cardinal-gray/vendors/cardinal-gray-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cardinal-gray-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cardinalgray.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://dev.cardinalgray.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.cardinalgray.com/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cardinalgray
- group: auth
  href: https://artifacts.apis.io/cardinal-gray/security/cardinal-gray-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cardinal-gray-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cardinalgray.com/
coverage:
  checked: '2026-12-13'
  detail: No OpenAPI, GraphQL, or other machine-readable contract was publicly accessible; GraphQL endpoint returned 401 and OpenAPI URLs required authentication.
  evidence:
  - status: 401
    url: https://api.cardinalgray.com/openapi.json
  reason: partner-login
  state: gated
created: '2026-12-13'
description: 'Cardinal Gray is a company surfaced via the API Evangelist harvest backlog (source: vc-portfolio; backed by y-combinator) and added to the network as a stub for full-pipeline profiling.'
json_schemas:
- name: DeleteTitleIdResponse
  property_count: 4
  slug: cardinal-gray-delete-title-id-response
- name: PatchTitleIdResponse
  property_count: 5
  slug: cardinal-gray-patch-title-id-response
- name: PostTitleIdDataRequest
  property_count: 4
  slug: cardinal-gray-post-title-id-data-request
- name: PostTitleIdFeesResponse
  property_count: 2
  slug: cardinal-gray-post-title-id-fees-response
- name: PostTitleIdSignRequest
  property_count: 5
  slug: cardinal-gray-post-title-id-sign-request
- name: PostTitleIdSignResponse
  property_count: 4
  slug: cardinal-gray-post-title-id-sign-response
jsonld:
- class_count: 11
  name: Cardinal Gray Context
  property_count: 21
  slug: cardinal-gray-context
layout: provider
modified: '2026-12-13'
name: Cardinal Gray
nav: Providers
network: true
overview: 'Cardinal Gray is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Auto Loans, Originations, Servicing, titling, and E-Signature.


  The Cardinal Gray catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Cardinal Gray''s developer surface includes changelog, documentation, API reference, and 15 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Cardinal Gray API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: cardinal-gray-rules
score:
  band: emerging
  composite: 25.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.18
      facet: regulatory
      mean: 15.1
      score: 13.9
      weight: 0.15
    base: 25.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.45
  coverage:
    artifact_dirs: 20
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 16.3
    discoverability: 60.7
    operational_transparency: 26.2
  previous_composite: 25.4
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
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cardinal Gray Domain Security
  slug: cardinal-gray-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cardinal-gray
tags:
- Auto Loans
- Originations
- Servicing
- titling
- E-Signature
- lien release
website: https://www.cardinalgray.com/
---
