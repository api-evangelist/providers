---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 18.0
  scored_at: '2026-11-28'
api_count: 2
apis:
- description: RESTful API for RCS messaging
  name: RCS API
  slug: rcs-api
- baseURL: https://api.ip1sms.com
  baseurl_source: declared
  description: 'iP1 SMS API as documented publicly: 29 operations. Contract generated from the documentation by API Evangelist (2026-11-16); not the provider''s own document.'
  name: iP1 SMS API
  slug: ip1sms-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/ip1sms/rules/ip1sms-rules.yml
  title: ''
  type: Spectral
  url: rules/ip1sms-rules.yml
- group: design
  href: https://artifacts.apis.io/ip1sms/json-ld/ip1sms-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ip1sms-context.jsonld
- group: design
  href: https://artifacts.apis.io/ip1sms/vocabulary/ip1sms-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ip1sms-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ip1sms/data-model/ip1sms-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ip1sms-data-model.yml
- group: auth
  href: https://artifacts.apis.io/ip1sms/authentication/ip1sms-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ip1sms-authentication.yml
- group: design
  href: https://artifacts.apis.io/ip1sms/conformance/ip1sms-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ip1sms-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ip1sms/llms/ip1sms-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ip1sms-llms.txt
- group: agent
  href: https://artifacts.apis.io/ip1sms/well-known/ip1sms-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ip1sms-well-known.yml
- group: other
  href: https://artifacts.apis.io/ip1sms/hosts/ip1sms-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ip1sms-hosts.yml
- group: other
  href: https://artifacts.apis.io/ip1sms/vendors/ip1sms-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ip1sms-vendors.yml
- group: build
  href: https://artifacts.apis.io/ip1sms/packages/ip1sms-packages.yml
  title: ''
  type: SDKs
  url: packages/ip1sms-packages.yml
- group: build
  href: https://artifacts.apis.io/ip1sms/packages/ip1sms-packages.yml
  title: ''
  type: Packages
  url: packages/ip1sms-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ip1sms.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ip1sms.com/en/developer/
- group: company
  title: ''
  type: Blog
  url: https://ip1sms.com/en/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.ip1sms.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/iP1SMS
- group: auth
  href: https://artifacts.apis.io/ip1sms/security/ip1sms-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ip1sms-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ip1sms.com/
created: '2026-11-16'
description: iP1 SMS provides smart SMS services for businesses, offering a gateway, web SMS, Outlook integration, bulk messaging, surveys, and RCS capabilities. Their platform supports secure multi‑factor authentication via SMS and integrates with Microsoft Outlook and other software, targeting enterprise communication needs.
image: https://ip1sms.com/wp-content/uploads/2025/04/sms-fran-datorn-nar-fram-pa-riktigt.png
json_schemas:
- name: GetApiMeChildrenChildResponse
  property_count: 7
  slug: ip1sms-get-api-me-children-child-response
- name: GetApiMeChildrenResponse
  property_count: 7
  slug: ip1sms-get-api-me-children-response
- name: GetV2BatchesResponse
  property_count: 16
  slug: ip1sms-get-v2-batches-response
- name: GetV2BatchesResponse2
  property_count: 16
  slug: ip1sms-get-v2-batches-response2
- name: GetV2ConversationsParticipantResponse
  property_count: 17
  slug: ip1sms-get-v2-conversations-participant-response
- name: GetV2LandingsResponse
  property_count: 7
  slug: ip1sms-get-v2-landings-response
jsonld:
- class_count: 34
  name: Ip1Sms Context
  property_count: 51
  slug: ip1sms-context
layout: provider
modified: '2026-11-16'
name: iP1 SMS
nav: Providers
network: true
overview: 'iP1 SMS is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, SMS, Communications, Enterprise, and Integration.


  The iP1 SMS catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  iP1 SMS''s developer surface includes authentication, engineering blog, documentation, and 16 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: iP1 SMS API Rules
  rule_count: 43
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 1
  slug: ip1sms-rules
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 20.4
      score: 9.2
      weight: 0.15
    base: 28.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.38
  coverage:
    artifact_dirs: 19
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 40.5
    discoverability: 73.2
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.4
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
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 9.2
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: iP1 SMS Authentication
  slug: ip1sms-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: iP1 SMS Domain Security
  slug: ip1sms-domain-security
  summary_line: TLSv1.3
slug: ip1sms
tags:
- Company
- SMS
- Communications
- Enterprise
- Integration
website: https://ip1sms.com/
---
