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
  score: 14.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'ThreatX API as documented publicly: 5 operations. Contract generated from the documentation by API Evangelist (2026-10-21); not the provider''s own document.'
  name: ThreatX API
  slug: threatx-api
artifact_total: 10
common:
- group: auth
  href: https://artifacts.apis.io/threatx/well-known/threatx-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/threatx-status-security.txt
- group: agent
  href: https://artifacts.apis.io/threatx/well-known/threatx-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/threatx-well-known.yml
- group: other
  href: https://artifacts.apis.io/threatx/vendors/threatx-vendors.yml
  title: ''
  type: Vendors
  url: vendors/threatx-vendors.yml
- group: design
  href: https://artifacts.apis.io/threatx/rules/threatx-rules.yml
  title: ''
  type: Spectral
  url: rules/threatx-rules.yml
- group: design
  href: https://artifacts.apis.io/threatx/json-ld/threatx-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/threatx-context.jsonld
- group: design
  href: https://artifacts.apis.io/threatx/vocabulary/threatx-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/threatx-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/threatx/data-model/threatx-data-model.yml
  title: ''
  type: DataModel
  url: data-model/threatx-data-model.yml
- group: operate
  href: https://artifacts.apis.io/threatx/changelog/threatx-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/threatx-changelog.yml
- group: design
  href: https://artifacts.apis.io/threatx/conformance/threatx-conformance.yml
  title: ''
  type: Conformance
  url: conformance/threatx-conformance.yml
- group: other
  href: https://artifacts.apis.io/threatx/hosts/threatx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/threatx-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.threatx.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.threatx.com/news/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.threatx.com/documentation/whats-new/
- group: auth
  href: https://artifacts.apis.io/threatx/security/threatx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/threatx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.threatx.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.threatx.com/documentation/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.threatx.com/documentation/using-threatx/
- group: operate
  title: ''
  type: Support
  url: https://www.threatx.com/security
- group: company
  title: ''
  type: Blog
  url: https://www.threatx.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.threatx.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.threatx.com/privacy-policy/
coverage:
  checked: '2026-10-21'
  detail: Documentation pages exist but provide no machine‑readable API specifications.
  evidence:
  - status: 200
    url: https://www.threatx.com/documentation/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-21'
description: ThreatX, now part of A10 Networks, provides API and application security solutions including API protection, bot management, DDoS mitigation, and risk‑based blocking. Their platform secures modern cloud‑native applications and APIs across multi‑cloud environments, offering managed services and on‑premise deployments for enterprises.
json_schemas:
- name: PostTxApiV1ChannelsHRequest
  property_count: 2
  slug: threatx-post-tx-api-v1-channels-hrequest
- name: PostTxApiV1ChannelsHResponse
  property_count: 1
  slug: threatx-post-tx-api-v1-channels-hresponse
- name: PostTxApiV1CustomersRequest
  property_count: 2
  slug: threatx-post-tx-api-v1-customers-request
- name: PostTxApiV1ListsRequest
  property_count: 4
  slug: threatx-post-tx-api-v1-lists-request
- name: PostTxApiV1LoginRequest
  property_count: 2
  slug: threatx-post-tx-api-v1-login-request
- name: PostTxApiV2LogsRequest
  property_count: 4
  slug: threatx-post-tx-api-v2-logs-request
jsonld:
- class_count: 9
  name: Threatx Context
  property_count: 7
  slug: threatx-context
layout: provider
modified: '2026-10-21'
name: ThreatX
nav: Providers
network: true
overview: 'ThreatX is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Security, API Protection, Bot Management, DDoS Mitigation, and Cloud Security.


  The ThreatX catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ThreatX''s developer surface includes changelog, documentation, getting-started guide, support, engineering blog, and 16 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: ThreatX API Rules
  rule_count: 32
  severity_counts:
    error: 28
    hint: 0
    info: 3
    warn: 1
  slug: threatx-rules
score:
  band: thin
  composite: 31.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 30.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.5
  coverage:
    artifact_dirs: 19
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 23.9
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 38.1
  previous_composite: 31.5
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/threatx/threatx-2026-11-03T144705.png
security:
- kind: domain-security
  name: ThreatX Domain Security
  slug: threatx-domain-security
  summary_line: TLSv1.3 · DMARC
slug: threatx
tags:
- Security
- API Protection
- Bot Management
- DDoS Mitigation
- Cloud Security
website: https://www.threatx.com/
---
