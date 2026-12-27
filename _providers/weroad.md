---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    markdown_negotiation: true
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
  score: 16.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: WeRoad API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-25); not the provider's own document.
  name: WeRoad API
  slug: weroad-api
artifact_total: 14
common:
- group: design
  href: https://artifacts.apis.io/weroad/rules/weroad-rules.yml
  title: ''
  type: Spectral
  url: rules/weroad-rules.yml
- group: design
  href: https://artifacts.apis.io/weroad/json-ld/weroad-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/weroad-context.jsonld
- group: design
  href: https://artifacts.apis.io/weroad/vocabulary/weroad-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/weroad-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/weroad/data-model/weroad-data-model.yml
  title: ''
  type: DataModel
  url: data-model/weroad-data-model.yml
- group: design
  href: https://artifacts.apis.io/weroad/conformance/weroad-conformance.yml
  title: ''
  type: Conformance
  url: conformance/weroad-conformance.yml
- group: agent
  href: https://artifacts.apis.io/weroad/llms/weroad-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/weroad-llms.txt
- group: auth
  href: https://artifacts.apis.io/weroad/well-known/weroad-weroad-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/weroad-weroad-security.txt
- group: auth
  href: https://artifacts.apis.io/weroad/well-known/weroad-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/weroad-security.txt
- group: auth
  href: https://artifacts.apis.io/weroad/well-known/weroad-my-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/weroad-my-security.txt
- group: auth
  href: https://artifacts.apis.io/weroad/well-known/weroad-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/weroad-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/weroad/well-known/weroad-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/weroad-api-security.txt
- group: agent
  href: https://artifacts.apis.io/weroad/well-known/weroad-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/weroad-well-known.yml
- group: other
  href: https://artifacts.apis.io/weroad/hosts/weroad-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/weroad-hosts.yml
- group: other
  href: https://artifacts.apis.io/weroad/vendors/weroad-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/weroad-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.weroad.com/security
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.zendesk.com/documentation/conversations/getting-started/key-concepts
- group: docs
  title: ''
  type: Documentation
  url: https://developer.zendesk.com/
- group: auth
  href: https://artifacts.apis.io/weroad/security/weroad-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/weroad-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/weroad/security/weroad-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/weroad-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.weroad.com/
- group: operate
  title: ''
  type: Support
  url: https://weroadsupport-travel.zendesk.com/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.weroad.com/legal/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.weroad.com/legal/privacy-policy
- group: company
  title: ''
  type: Partners
  url: https://www.weroad.com/partners
- group: company
  title: ''
  type: Press
  url: https://www.weroad.com/press
- group: company
  title: ''
  type: Careers
  url: https://career.weroad.travel
- group: operate
  title: ''
  type: Contact
  url: https://www.weroad.com/contacts
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/weroad/
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/weroad
created: '2026-12-25'
description: WeRoad (WeRoad S.p.A., Milan, Italy) is a travel company organising small group tours for solo travelers who want to travel with people their own age, with departures all year to destinations around the world, each group led by a WeRoad coordinator. It also runs partner programmes for affiliates, travel trade and trip creators, and team travel offers. No public developer API or documentation was found on its site.
image: https://cdn.weroad.io/common/images/favicons/apple-touch-icon.png
json_schemas:
- name: GetV2DealsResponse
  property_count: 2
  slug: weroad-get-v2-deals-response
- name: PostApiV2ChatChatsRequest
  property_count: 5
  slug: weroad-post-api-v2-chat-chats-request
- name: PostApiV2ChatChatsResponse
  property_count: 12
  slug: weroad-post-api-v2-chat-chats-response
- name: PostV2DealsResponse
  property_count: 2
  slug: weroad-post-v2-deals-response
- name: PostV2DealsUpsertResponse
  property_count: 2
  slug: weroad-post-v2-deals-upsert-response
- name: PutV2DealsIdRequest
  property_count: 16
  slug: weroad-put-v2-deals-id-request
jsonld:
- class_count: 37
  name: Weroad Context
  property_count: 67
  slug: weroad-context
layout: provider
modified: '2026-12-25'
name: WeRoad
nav: Providers
network: true
overview: 'WeRoad is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Travel, Group Travel, Tour Operator, and Tourism.


  The WeRoad catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  WeRoad''s developer surface includes getting-started guide, documentation, support, and 26 more developer resources.'
plans:
- name: WeRoad Plans Pricing
  plan_count: 0
  slug: weroad-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: WeRoad Rate Limits
  slug: weroad-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: WeRoad API Rules
  rule_count: 43
  severity_counts:
    error: 39
    hint: 0
    info: 3
    warn: 1
  slug: weroad-rules
score:
  band: thin
  composite: 29.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    base: 27.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.17
  coverage:
    artifact_dirs: 21
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 25.6
    discoverability: 76.8
    operational_transparency: 9.5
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: WeRoad Authentication
  slug: weroad-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: WeRoad Domain Security
  slug: weroad-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: WeRoad Vulnerability Disclosure
  slug: weroad-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: weroad
tags:
- Company
- Travel
- Group Travel
- Tour Operator
- Tourism
- Consumer
- Italy
website: https://www.weroad.com/
---
