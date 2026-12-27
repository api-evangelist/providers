---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    operation_distinctiveness: na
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Perkville offers a loyalty and referral platform with a developer API documented at the Perkville Docs site.
  name: Perkville API
  slug: perkville-api-2
- baseURL: https://api.perkville.com
  baseurl_source: declared
  description: 'Perkville API as documented publicly: 51 operations. Contract generated from the documentation by API Evangelist (2026-11-16); not the provider''s own document.'
  name: Perkville API
  slug: perkville-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/perkville/plans/perkville-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/perkville-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/perkville/rules/perkville-rules.yml
  title: ''
  type: Spectral
  url: rules/perkville-rules.yml
- group: design
  href: https://artifacts.apis.io/perkville/json-ld/perkville-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/perkville-context.jsonld
- group: design
  href: https://artifacts.apis.io/perkville/vocabulary/perkville-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/perkville-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/perkville/data-model/perkville-data-model.yml
  title: ''
  type: DataModel
  url: data-model/perkville-data-model.yml
- group: operate
  href: https://artifacts.apis.io/perkville/changelog/perkville-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/perkville-changelog.yml
- group: auth
  href: https://artifacts.apis.io/perkville/authentication/perkville-authentication.yml
  title: ''
  type: Authentication
  url: authentication/perkville-authentication.yml
- group: design
  href: https://artifacts.apis.io/perkville/conformance/perkville-conformance.yml
  title: ''
  type: Conformance
  url: conformance/perkville-conformance.yml
- group: agent
  href: https://artifacts.apis.io/perkville/llms/perkville-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/perkville-llms.txt
- group: agent
  href: https://artifacts.apis.io/perkville/well-known/perkville-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/perkville-well-known.yml
- group: other
  href: https://artifacts.apis.io/perkville/hosts/perkville-hosts.yml
  title: ''
  type: Hosts
  url: hosts/perkville-hosts.yml
- group: other
  href: https://artifacts.apis.io/perkville/vendors/perkville-vendors.yml
  title: ''
  type: Vendors
  url: vendors/perkville-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.perkville.com/terms
- group: auth
  title: ''
  type: Security
  url: https://info.perkville.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://info.perkville.com/privacy
- group: start
  title: ''
  type: Login
  url: https://www.perkville.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.perkville.com/developers/home/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.perkville.com/overview/release-notes
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.perkville.com/features/settings/location-setup
- group: auth
  href: https://artifacts.apis.io/perkville/security/perkville-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/perkville-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://perkville.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.perkville.com/
- group: docs
  title: ''
  type: APIReference
  url: https://www.perkville.com/developers/docs/v2/
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.perkville.com/overview/pricing
- group: company
  title: ''
  type: Blog
  url: https://info.perkville.com/blog
- group: operate
  title: ''
  type: Support
  url: https://docs.perkville.com/overview/support
coverage:
  checked: '2026-11-16'
  detail: Documentation is rendered via GitBook with no publicly available OpenAPI or other machine‑readable contract.
  evidence:
  - status: 404
    url: https://docs.perkville.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-16'
description: Perkville provides a customer loyalty and referral platform that helps brands and businesses engage members, automate referrals, and reward actions. The SaaS solution integrates with point‑of‑sale, membership, and CRM systems, offering features like points, challenges, multilingual support, and detailed reporting. It serves industries such as fitness, hospitality, and non‑profits, enabling enterprises to boost retention, increase revenue, and turn customers into brand advocates through a flexible, mobile‑friendly interface.
json_schemas:
- name: GetV2ChallengesViewResponse
  property_count: 27
  slug: perkville-get-v2-challenges-view-response
- name: GetV2ConnectionLevelProgressResponse
  property_count: 7
  slug: perkville-get-v2-connection-level-progress-response
- name: GetV2LevelsViewResponse
  property_count: 14
  slug: perkville-get-v2-levels-view-response
- name: GetV2LocationsLocationidResponse
  property_count: 12
  slug: perkville-get-v2-locations-locationid-response
- name: GetV2RedeemingResponse
  property_count: 23
  slug: perkville-get-v2-redeeming-response
- name: PostV2PerksResponse
  property_count: 21
  slug: perkville-post-v2-perks-response
jsonld:
- class_count: 61
  name: Perkville Context
  property_count: 209
  slug: perkville-context
layout: provider
modified: '2026-11-16'
name: Perkville
nav: Providers
network: true
overview: 'Perkville is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Loyalty, Software-as-a-Service, Customer Engagement, Referral Program, and Marketing.


  The Perkville catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Perkville''s developer surface includes changelog, authentication, getting-started guide, documentation, API reference, pricing, engineering blog, and 19 more developer resources.'
plans:
- name: Perkville Plans Pricing
  plan_count: 12
  slug: perkville-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Perkville API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: perkville-rules
score:
  band: developing
  composite: 46.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 44.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.17
  coverage:
    artifact_dirs: 21
    catalog_earned: 67.8
    catalog_earned_first_party: 12.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 30.1
    developer_ergonomics: 55.8
    discoverability: 60.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.2
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Perkville Authentication
  slug: perkville-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Perkville Domain Security
  slug: perkville-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: perkville
tags:
- Loyalty
- Software-as-a-Service
- Customer Engagement
- Referral Program
- Marketing
website: https://perkville.com/
---
