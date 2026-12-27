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
    operation_distinctiveness: na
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
  score: 13.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: USAnaru provides searchable data about U.S. boarding schools via its website.
  name: USAnaru API
  slug: usanaru-api
- baseURL: https://usanaru.com
  baseurl_source: declared
  description: USAnaru API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: USAnaru API
  slug: usanaru-com-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/usanaru-com/rules/usanaru-com-rules.yml
  title: ''
  type: Spectral
  url: rules/usanaru-com-rules.yml
- group: design
  href: https://artifacts.apis.io/usanaru-com/json-ld/usanaru-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/usanaru-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/usanaru-com/vocabulary/usanaru-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/usanaru-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/usanaru-com/data-model/usanaru-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/usanaru-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/usanaru-com/security/usanaru-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/usanaru-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/usanaru-com/conformance/usanaru-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/usanaru-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/usanaru-com/llms/usanaru-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usanaru-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/usanaru-com/well-known/usanaru-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/usanaru-com-security.txt
- group: agent
  href: https://artifacts.apis.io/usanaru-com/well-known/usanaru-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/usanaru-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/usanaru-com/hosts/usanaru-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/usanaru-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://usanaru.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://usanaru.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://usanaru.com/news
- group: start
  title: ''
  type: Login
  url: https://usanaru.com/auth/login
- group: docs
  title: ''
  type: APIReference
  url: https://usanaru.com/developers
- group: auth
  href: https://artifacts.apis.io/usanaru-com/security/usanaru-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/usanaru-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/usanaru-com/security/usanaru-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usanaru-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usanaru.com/
created: '2026-11-27'
description: USAnaru™ provides a comprehensive online platform that aggregates information about U.S. boarding schools for international students. It offers searchable databases of schools, visa guidance, tuition costs, and program details, helping students, parents, and education agents make informed decisions about studying in the United States. The service also supplies API and MCP endpoints for developers to integrate school data into applications, with usage restrictions outlined in its licensing terms.
image: https://usanaru.com/static/uploads/site_og_image.jpg?v=1792945198
json_schemas:
- name: GetApiV1AiVisibilityResponse
  property_count: 18
  slug: usanaru-com-get-api-v1-ai-visibility-response
- name: GetApiV1HelpersResponse
  property_count: 10
  slug: usanaru-com-get-api-v1-helpers-response
- name: GetApiV1SchoolViewsResponse
  property_count: 18
  slug: usanaru-com-get-api-v1-school-views-response
- name: GetApiV1SchoolsResponse
  property_count: 19
  slug: usanaru-com-get-api-v1-schools-response
- name: GetApiV1StatsResponse
  property_count: 13
  slug: usanaru-com-get-api-v1-stats-response
- name: GetApiV1TestsSatResponse
  property_count: 36
  slug: usanaru-com-get-api-v1-tests-sat-response
jsonld:
- class_count: 32
  name: Usanaru Com Context
  property_count: 164
  slug: usanaru-com-context
layout: provider
modified: '2026-11-27'
name: USAnaru
nav: Providers
network: true
overview: 'USAnaru is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Education, International Students, Boarding Schools, and Data Platform.


  The USAnaru catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  USAnaru''s developer surface includes API reference and 17 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: USAnaru API Rules
  rule_count: 38
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 3
  slug: usanaru-com-rules
score:
  band: emerging
  composite: 26.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.92
      facet: regulatory
      mean: 18.4
      score: 24.5
      weight: 0.15
    base: 25.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.05
  coverage:
    artifact_dirs: 16
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 7.0
    discoverability: 67.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: USAnaru Domain Security
  slug: usanaru-com-domain-security
  summary_line: DMARC
- kind: vulnerability-disclosure
  name: USAnaru Vulnerability Disclosure
  slug: usanaru-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: usanaru-com
tags:
- Education
- International Students
- Boarding Schools
- Data Platform
website: https://usanaru.com/
---
