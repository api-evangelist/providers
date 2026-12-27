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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public API not available; the platform provides a web portal for candidates and employers without a public developer API.
  name: Pymetrics API
  slug: pymetrics-api-2
- description: Pymetrics API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-17); not the provider's own document.
  name: Pymetrics API
  slug: pymetrics-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/pymetrics/rules/pymetrics-rules.yml
  title: ''
  type: Spectral
  url: rules/pymetrics-rules.yml
- group: design
  href: https://artifacts.apis.io/pymetrics/json-ld/pymetrics-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pymetrics-context.jsonld
- group: design
  href: https://artifacts.apis.io/pymetrics/vocabulary/pymetrics-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pymetrics-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pymetrics/data-model/pymetrics-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pymetrics-data-model.yml
- group: design
  href: https://artifacts.apis.io/pymetrics/conventions/pymetrics-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pymetrics-conventions.yml
- group: auth
  href: https://artifacts.apis.io/pymetrics/authentication/pymetrics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pymetrics-authentication.yml
- group: design
  href: https://artifacts.apis.io/pymetrics/conformance/pymetrics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pymetrics-conformance.yml
- group: other
  href: https://artifacts.apis.io/pymetrics/hosts/pymetrics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pymetrics-hosts.yml
- group: other
  href: https://artifacts.apis.io/pymetrics/vendors/pymetrics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pymetrics-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pymetrics.com/terms-of-service/
- group: start
  title: ''
  type: Login
  url: https://www.pymetrics.com/login/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.zendesk.com/documentation/conversations/getting-started/key-concepts
- group: docs
  title: ''
  type: Documentation
  url: https://developer.zendesk.com/
- group: auth
  href: https://artifacts.apis.io/pymetrics/security/pymetrics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pymetrics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pymetrics.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pymetrics.com/privacy/notice/?next=/login/
- group: operate
  title: ''
  type: Support
  url: https://pymetrics.zendesk.com/
coverage:
  checked: '2026-12-17'
  detail: Pymetrics offers a web portal for candidates and employers but provides no public developer API.
  evidence:
  - status: 200
    url: https://www.pymetrics.com/login/
  reason: tenant-only
  state: none
created: '2026-12-17'
description: Pymetrics provides a platform that uses neuroscience‑based games and AI to assess candidates' cognitive and emotional traits, helping employers make data‑driven hiring decisions. The company has been acquired by Harver, expanding its talent assessment suite. Its web portal offers login for candidates and employers, a privacy notice, and links to support resources. Pymetrics aims to improve hiring outcomes by matching people to roles where they are likely to succeed.
image: https://www.pymetrics.com/static/base/img/branding/ogimage.jpg
json_schemas:
- name: GetApiV2ChatBansBanidResponse
  property_count: 7
  slug: pymetrics-get-api-v2-chat-bans-banid-response
- name: GetApiV2ChatBansResponse
  property_count: 2
  slug: pymetrics-get-api-v2-chat-bans-response
- name: GetApiV2ChatGoalsResponse
  property_count: 7
  slug: pymetrics-get-api-v2-chat-goals-response
- name: PostApiV2ChatChatsRequest
  property_count: 5
  slug: pymetrics-post-api-v2-chat-chats-request
- name: PostApiV2ChatChatsResponse
  property_count: 12
  slug: pymetrics-post-api-v2-chat-chats-response
- name: PutApiV2ChatGoalsGoalidResponse
  property_count: 7
  slug: pymetrics-put-api-v2-chat-goals-goalid-response
jsonld:
- class_count: 12
  name: Pymetrics Context
  property_count: 26
  slug: pymetrics-context
layout: provider
modified: '2026-12-17'
name: Pymetrics
nav: Providers
network: true
overview: 'Pymetrics is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hiring, Artificial Intelligence, Neuroscience, and Assessment.


  The Pymetrics catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pymetrics'' developer surface includes authentication, getting-started guide, documentation, support, and 13 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Pymetrics API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: pymetrics-rules
score:
  band: thin
  composite: 28.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 28.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.84
  coverage:
    artifact_dirs: 17
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 37.2
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.8
  provenance:
    conformance: derived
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
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Pymetrics Authentication
  slug: pymetrics-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: Pymetrics Domain Security
  slug: pymetrics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pymetrics
tags:
- Company
- Hiring
- Artificial Intelligence
- Neuroscience
- Assessment
website: https://pymetrics.com
---
