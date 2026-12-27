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
    event_surface_described: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Uniper Care API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-24); not the provider's own document.
  name: Uniper Care API
  slug: uniper-care-api
artifact_total: 13
asyncapis:
- description: ''
  name: Uniper Care Webhooks
  slug: uniper-care-webhooks
common:
- group: other
  href: https://artifacts.apis.io/uniper-care/vendors/uniper-care-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/uniper-care-vendors.yml
- group: design
  href: https://artifacts.apis.io/uniper-care/rules/uniper-care-rules.yml
  title: ''
  type: Spectral
  url: rules/uniper-care-rules.yml
- group: design
  href: https://artifacts.apis.io/uniper-care/json-ld/uniper-care-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/uniper-care-context.jsonld
- group: design
  href: https://artifacts.apis.io/uniper-care/vocabulary/uniper-care-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/uniper-care-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/uniper-care/asyncapi/uniper-care-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/uniper-care-webhooks.yml
- group: design
  href: https://artifacts.apis.io/uniper-care/data-model/uniper-care-data-model.yml
  title: ''
  type: DataModel
  url: data-model/uniper-care-data-model.yml
- group: design
  href: https://artifacts.apis.io/uniper-care/conformance/uniper-care-conformance.yml
  title: ''
  type: Conformance
  url: conformance/uniper-care-conformance.yml
- group: agent
  href: https://artifacts.apis.io/uniper-care/llms/uniper-care-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/uniper-care-llms.txt
- group: other
  href: https://artifacts.apis.io/uniper-care/hosts/uniper-care-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/uniper-care-hosts.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.zendesk.com/documentation/conversations/getting-started/key-concepts
- group: docs
  title: ''
  type: Documentation
  url: https://developer.zendesk.com/
- group: auth
  href: https://artifacts.apis.io/uniper-care/security/uniper-care-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uniper-care-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://unipercare.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://unipercare.zendesk.com/hc/en-us
- group: start
  title: ''
  type: Login
  url: https://online.unipercare.com/en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://online.unipercare.com/en/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://online.unipercare.com/en/terms-of-use
coverage:
  checked: '2026-12-24'
  detail: unipercare.com is a WordPress marketing site whose llms.txt and sitemap list only a home page and a placeholder post, and online.unipercare.com is a Next.js member app; neither names an API, developer docs or spec, and the only API-like surfaces (Zendesk help center, its 401 MCP route) belong to the vendor Zendesk, not Uniper.
  evidence:
  - status: 200
    url: https://unipercare.com/
  - status: 200
    url: https://unipercare.com/llms.txt
  - status: 200
    url: https://unipercare.com/sitemap.xml
  - status: 200
    url: https://online.unipercare.com/en
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Uniper Care (Uniper) delivers live classes, social groups, brain and memory games and family video calls to older adults through the TV they already own, using a Uniper TV kit (box, camera and remote) plus a companion mobile app and member site. It sells to Medicare Advantage and Medicaid health plans, Area Agencies on Aging and community organizations, and home care and senior living providers, with participation reporting so care teams can follow up with members. No public developer API is published.
image: https://online.unipercare.com/icons/icon-512X512.png
json_schemas:
- name: GetV2DealsResponse
  property_count: 2
  slug: uniper-care-get-v2-deals-response
- name: GetV2LeadsResponse
  property_count: 2
  slug: uniper-care-get-v2-leads-response
- name: PostV2DealsUpsertResponse
  property_count: 2
  slug: uniper-care-post-v2-deals-upsert-response
- name: PostV2LeadsResponse
  property_count: 2
  slug: uniper-care-post-v2-leads-response
- name: PostV2LeadsUpsertResponse
  property_count: 2
  slug: uniper-care-post-v2-leads-upsert-response
- name: PutV2DealsIdRequest
  property_count: 16
  slug: uniper-care-put-v2-deals-id-request
jsonld:
- class_count: 65
  name: Uniper Care Context
  property_count: 73
  slug: uniper-care-context
layout: provider
modified: '2026-12-24'
name: Uniper Care
nav: Providers
network: true
overview: 'Uniper Care is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Aging, Senior Care, and Social Connection.


  The Uniper Care catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Uniper Care''s developer surface includes getting-started guide, documentation, and 15 more developer resources.'
plans:
- name: Uniper Care Plans Pricing
  plan_count: 0
  slug: uniper-care-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: Uniper Care Rate Limits
  slug: uniper-care-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Uniper Care API Rules
  rule_count: 43
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 3
  slug: uniper-care-rules
score:
  band: thin
  composite: 29.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 12.1
      score: 11.5
      weight: 0.15
    base: 29.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.49
  coverage:
    artifact_dirs: 20
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 35.7
    developer_ergonomics: 25.6
    discoverability: 64.3
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Uniper Care Domain Security
  slug: uniper-care-domain-security
  summary_line: TLSv1.3 · DMARC
slug: uniper-care
tags:
- Company
- Healthcare
- Aging
- Senior Care
- Social Connection
- Telehealth
- Health Plans
- Wellness
website: https://unipercare.com/
---
