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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for QuickCasa AI leasing platform, documented at the developer portal.
  name: QuickCasa API
  slug: quickcasa-api
- description: 'QuickCasa API as documented publicly: 6 operations. Contract generated from the documentation by API Evangelist (2026-11-22); not the provider''s own document.'
  name: QuickCasa API
  slug: quickcasa-ai-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/quickcasa-ai/rules/quickcasa-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/quickcasa-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/quickcasa-ai/json-ld/quickcasa-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/quickcasa-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/quickcasa-ai/vocabulary/quickcasa-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/quickcasa-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/quickcasa-ai/data-model/quickcasa-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/quickcasa-ai-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.quickcasa.ai/
- group: design
  href: https://artifacts.apis.io/quickcasa-ai/conformance/quickcasa-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/quickcasa-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/quickcasa-ai/llms/quickcasa-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quickcasa-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/quickcasa-ai/well-known/quickcasa-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/quickcasa-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/quickcasa-ai/hosts/quickcasa-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/quickcasa-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/quickcasa-ai/vendors/quickcasa-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/quickcasa-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://quickcasa.ai/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.quickcasa.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://quickcasa.ai/privacy
- group: other
  title: ''
  type: Leadership
  url: https://quickcasa.ai/team
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.quickcasa.ai/
- group: operate
  title: ''
  type: ChangeLog
  url: https://quickcasa.ai/whats-new
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/QuickCasa
- group: auth
  href: https://artifacts.apis.io/quickcasa-ai/security/quickcasa-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/quickcasa-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/quickcasa-ai/security/quickcasa-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quickcasa-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://quickcasa.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://quickcasa.ai/get-started
- group: operate
  title: ''
  type: Support
  url: https://quickcasa.ai/contact
- group: company
  title: ''
  type: Blog
  url: https://quickcasa.ai/news
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/quickcasa
coverage:
  checked: '2026-11-22'
  detail: Developer portal pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://developer.quickcasa.ai/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-22'
description: QuickCasa provides an AI-powered leasing platform for property managers, automating lead qualification, communication across phone, SMS, email, web chat, WhatsApp, Messenger, Instagram, and Zalo. The system scores prospects, schedules tours, and streamlines lease signing, aiming to increase occupancy and reduce manual effort for rental teams.
image: https://firebasestorage.googleapis.com/v0/b/quick-casa.appspot.com/o/media-library%2FUYQOS44t7Su7gyoV9m7s%2Ftemp_b1066aa6d3eb4be3be1a6c678b8ddd2c.webp?alt=media&token=7b35e4bf-33f2-4e8d-9d1a-66247eae431c
json_schemas:
- name: DeleteV1MediaIdResponse
  property_count: 2
  slug: quickcasa-ai-delete-v1-media-id-response
- name: GetV1LeadsIdResponse
  property_count: 2
  slug: quickcasa-ai-get-v1-leads-id-response
- name: PostV1CadenceWebhooksTokenRequest
  property_count: 1
  slug: quickcasa-ai-post-v1-cadence-webhooks-token-request
- name: PostV1LeadsResponse
  property_count: 2
  slug: quickcasa-ai-post-v1-leads-response
- name: PutV1EntitiesIdResponse
  property_count: 2
  slug: quickcasa-ai-put-v1-entities-id-response
jsonld:
- class_count: 5
  name: Quickcasa Ai Context
  property_count: 3
  slug: quickcasa-ai-context
layout: provider
modified: '2026-11-22'
name: QuickCasa
nav: Providers
network: true
overview: 'QuickCasa is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Artificial Intelligence, Leasing, Property Management, and Software-as-a-Service.


  The QuickCasa catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  QuickCasa''s developer surface includes changelog, getting-started guide, support, engineering blog, and 20 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: QuickCasa API Rules
  rule_count: 42
  severity_counts:
    error: 38
    hint: 0
    info: 3
    warn: 1
  slug: quickcasa-ai-rules
score:
  band: thin
  composite: 32.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 15.1
      score: 23.8
      weight: 0.15
    base: 31.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.72
  coverage:
    artifact_dirs: 18
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 25.2
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.7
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
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: QuickCasa Domain Security
  slug: quickcasa-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: QuickCasa Trust Center
  slug: quickcasa-ai-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS
slug: quickcasa-ai
tags:
- Real Estate
- Artificial Intelligence
- Leasing
- Property Management
- Software-as-a-Service
website: https://quickcasa.ai/
---
