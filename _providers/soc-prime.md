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
  score: 12.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: SOC Prime provides a content list API documented at the help site.
  name: SOC Prime API
  slug: soc-prime-api-2
- baseURL: https://api.tdm.socprime.com
  baseurl_source: declared
  description: SOC Prime API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-17); not the provider's own document.
  name: SOC Prime API
  slug: soc-prime-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/soc-prime/vendors/soc-prime-vendors.yml
  title: ''
  type: Vendors
  url: vendors/soc-prime-vendors.yml
- group: design
  href: https://artifacts.apis.io/soc-prime/rules/soc-prime-rules.yml
  title: ''
  type: Spectral
  url: rules/soc-prime-rules.yml
- group: design
  href: https://artifacts.apis.io/soc-prime/json-ld/soc-prime-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/soc-prime-context.jsonld
- group: design
  href: https://artifacts.apis.io/soc-prime/vocabulary/soc-prime-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/soc-prime-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/soc-prime/data-model/soc-prime-data-model.yml
  title: ''
  type: DataModel
  url: data-model/soc-prime-data-model.yml
- group: operate
  href: https://artifacts.apis.io/soc-prime/changelog/soc-prime-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/soc-prime-changelog.yml
- group: design
  href: https://artifacts.apis.io/soc-prime/conformance/soc-prime-conformance.yml
  title: ''
  type: Conformance
  url: conformance/soc-prime-conformance.yml
- group: agent
  href: https://artifacts.apis.io/soc-prime/llms/soc-prime-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/soc-prime-llms.txt
- group: auth
  href: https://artifacts.apis.io/soc-prime/well-known/soc-prime-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/soc-prime-help-security.txt
- group: agent
  href: https://artifacts.apis.io/soc-prime/well-known/soc-prime-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/soc-prime-well-known.yml
- group: other
  href: https://artifacts.apis.io/soc-prime/hosts/soc-prime-hosts.yml
  title: ''
  type: Hosts
  url: hosts/soc-prime-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://my.socprime.com/tos/
- group: operate
  title: ''
  type: Support
  url: https://help.socprime.com/en/
- group: start
  title: ''
  type: SignUp
  url: https://tdm.socprime.com/signup?ref=socprime
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://my.socprime.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://socprime.com/news/darkpulsar/
- group: other
  title: ''
  type: Leadership
  url: https://socprime.com/leadership/
- group: company
  title: ''
  type: Blog
  url: https://socprime.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.socprime.com/en/articles/6261236-automation-getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://help.socprime.com/
- group: auth
  href: https://artifacts.apis.io/soc-prime/security/soc-prime-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/soc-prime-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://socprime.com
coverage:
  checked: '2026-12-17'
  detail: Help site provides API documentation in markdown but no OpenAPI or other machine‑readable contract is published.
  evidence:
  - status: 200
    url: https://help.socprime.com/en/articles/6265791-api.md
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: SOC Prime provides a threat intelligence platform that aggregates, curates, and delivers actionable cyber threat data to security teams. Their service includes a searchable knowledge base, automated alerts, and integration with security tools to help organizations prioritize and respond to emerging threats. The platform aims to reduce the time to detect and mitigate attacks by offering real‑time insights and contextual information about adversary tactics, techniques, and procedures.
image: https://socprime.com/wp-content/uploads/SOCPrime_.jpg
json_schemas:
- name: GetV1ActiveThreatsGetUpdatesResponse
  property_count: 6
  slug: soc-prime-get-v1-active-threats-get-updates-response
- name: GetV1CustomFieldMappingResponse
  property_count: 6
  slug: soc-prime-get-v1-custom-field-mapping-response
- name: GetV1EventAnalysesResponse
  property_count: 4
  slug: soc-prime-get-v1-event-analyses-response
- name: PostV1UncoderIocGenerateQueryRequest
  property_count: 9
  slug: soc-prime-post-v1-uncoder-ioc-generate-query-request
- name: PostV1UncoderReverseResponse
  property_count: 8
  slug: soc-prime-post-v1-uncoder-reverse-response
- name: PostV1UncoderWardenResponse
  property_count: 8
  slug: soc-prime-post-v1-uncoder-warden-response
jsonld:
- class_count: 35
  name: Soc Prime Context
  property_count: 57
  slug: soc-prime-context
layout: provider
modified: '2026-12-17'
name: SOC Prime
nav: Providers
network: true
overview: 'SOC Prime is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Threat Intelligence, Cybersecurity, Threat Detection, Security Operations, and SOC Prime.


  The SOC Prime catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SOC Prime''s developer surface includes changelog, support, signup flow, engineering blog, getting-started guide, documentation, and 16 more developer resources.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: SOC Prime API Rules
  rule_count: 39
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 5
  slug: soc-prime-rules
score:
  band: thin
  composite: 33.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    base: 32.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.27
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 27.9
    discoverability: 78.6
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.3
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
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SOC Prime Domain Security
  slug: soc-prime-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: soc-prime
tags:
- Threat Intelligence
- Cybersecurity
- Threat Detection
- Security Operations
- SOC Prime
website: https://socprime.com
---
