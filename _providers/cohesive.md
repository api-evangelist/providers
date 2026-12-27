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
- description: API documentation for Cohesive AI-powered growth engine
  name: Cohesive API
  slug: cohesive-api-2
- description: Cohesive API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-14); not the provider's own document.
  name: Cohesive API
  slug: cohesive-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/cohesive/rules/cohesive-rules.yml
  title: ''
  type: Spectral
  url: rules/cohesive-rules.yml
- group: design
  href: https://artifacts.apis.io/cohesive/json-ld/cohesive-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cohesive-context.jsonld
- group: design
  href: https://artifacts.apis.io/cohesive/vocabulary/cohesive-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cohesive-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cohesive/data-model/cohesive-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cohesive-data-model.yml
- group: design
  href: https://artifacts.apis.io/cohesive/conformance/cohesive-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cohesive-conformance.yml
- group: other
  href: https://artifacts.apis.io/cohesive/hosts/cohesive-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cohesive-hosts.yml
- group: other
  href: https://artifacts.apis.io/cohesive/vendors/cohesive-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cohesive-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getcohesiveai.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getcohesiveai.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://getcohesiveai.com/blog
- group: auth
  href: https://artifacts.apis.io/cohesive/security/cohesive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cohesive-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getcohesiveai.com
coverage:
  checked: '2026-12-14'
  detail: Developer portal at /api-docs returns HTML rendered by JavaScript, no machine‑readable OpenAPI spec found.
  evidence:
  - status: 200
    url: https://getcohesiveai.com/api-docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: Cohesive is an AI‑powered growth engine that helps businesses selling locally to find, reach, and follow up with nearby prospects. It automates prospecting, outreach, follow‑up, and lead management for companies targeting local businesses, property owners, and commercial facilities, delivering a streamlined sales pipeline and higher conversion rates.
json_schemas:
- name: GetApiCampaignidConversationResponse
  property_count: 3
  slug: cohesive-get-api-campaignid-conversation-response
- name: GetApiCampaignidInboxAllResponse
  property_count: 7
  slug: cohesive-get-api-campaignid-inbox-all-response
- name: GetApiCampaignidInboxRepliesResponse
  property_count: 7
  slug: cohesive-get-api-campaignid-inbox-replies-response
- name: GetApiCampaignsResponse
  property_count: 6
  slug: cohesive-get-api-campaigns-response
- name: PostApiCampaignidForwardRequest
  property_count: 8
  slug: cohesive-post-api-campaignid-forward-request
- name: PostApiCampaignidReplyRequest
  property_count: 11
  slug: cohesive-post-api-campaignid-reply-request
jsonld:
- class_count: 8
  name: Cohesive Context
  property_count: 29
  slug: cohesive-context
layout: provider
modified: '2026-12-14'
name: Cohesive
nav: Providers
network: true
overview: 'Cohesive is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Sales, Lead Management, and Local Business.


  The Cohesive catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cohesive''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Cohesive API Rules
  rule_count: 48
  severity_counts:
    error: 45
    hint: 0
    info: 2
    warn: 1
  slug: cohesive-rules
score:
  band: emerging
  composite: 18.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.39
      facet: regulatory
      mean: 15.1
      score: 12.5
      weight: 0.15
    base: 18.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.6
  coverage:
    artifact_dirs: 16
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 28.5
    developer_ergonomics: 2.3
    discoverability: 53.6
    operational_transparency: 0.0
  previous_composite: 18.6
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cohesive Domain Security
  slug: cohesive-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: cohesive
tags:
- Company
- Artificial Intelligence
- Sales
- Lead Management
- Local Business
website: https://getcohesiveai.com
---
