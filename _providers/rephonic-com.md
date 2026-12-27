---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 18.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for accessing podcast listener estimates, transcripts and contacts.
  name: Rephonic Podcast API
  slug: rephonic-podcast-api
- baseURL: https://api.rephonic.com
  baseurl_source: declared
  description: 'Rephonic API as documented publicly: 56 operations. Contract generated from the documentation by API Evangelist (2026-11-23); not the provider''s own document.'
  name: Rephonic API
  slug: rephonic-com-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/rephonic-com/plans/rephonic-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rephonic-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rephonic-com/rules/rephonic-com-rules.yml
  title: ''
  type: Spectral
  url: rules/rephonic-com-rules.yml
- group: design
  href: https://artifacts.apis.io/rephonic-com/json-ld/rephonic-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rephonic-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/rephonic-com/vocabulary/rephonic-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rephonic-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/rephonic-com/data-model/rephonic-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rephonic-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/rephonic-com/conventions/rephonic-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rephonic-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/rephonic-com/authentication/rephonic-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rephonic-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/rephonic-com/conformance/rephonic-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rephonic-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rephonic-com/llms/rephonic-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rephonic-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/rephonic-com/well-known/rephonic-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rephonic-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/rephonic-com/hosts/rephonic-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rephonic-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/rephonic-com/vendors/rephonic-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rephonic-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.rephonic.com
- group: company
  title: ''
  type: Newsroom
  url: https://rephonic.com/charts/apple/italy/news
- group: start
  title: ''
  type: Login
  url: https://rephonic.com/login
- group: company
  title: ''
  type: Blog
  url: https://rephonic.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://help.rephonic.com/start-here/quick-start
- group: auth
  href: https://artifacts.apis.io/rephonic-com/security/rephonic-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rephonic-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rephonic.com/
- group: docs
  title: ''
  type: Documentation
  url: https://rephonic.com/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://rephonic.com/pricing
- group: company
  title: ''
  type: About
  url: https://rephonic.com/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rephonic.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rephonic.com/legal/terms-of-service
coverage:
  checked: '2026-11-23'
  detail: Developers page provides API docs but no OpenAPI or other machine-readable contract.
  evidence:
  - status: 200
    url: https://rephonic.com/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: Rephonic provides the most complete podcast database for marketers, PR teams, and founders, offering listener demographics, contact information, and episode data across over four million podcasts. Their platform enables users to discover, research, and pitch high-impact podcast guest appearances and advertising opportunities, streamlining outreach and saving countless hours of manual data collection.
image: https://rephonic.com/sharer.png
json_schemas:
- name: GetApiAccountsQuotaResponse
  property_count: 2
  slug: rephonic-com-get-api-accounts-quota-response
- name: GetApiCommonProfessionsResponse
  property_count: 1
  slug: rephonic-com-get-api-common-professions-response
- name: GetApiEpisodesResponse
  property_count: 4
  slug: rephonic-com-get-api-episodes-response
- name: GetApiReviewsResponse
  property_count: 4
  slug: rephonic-com-get-api-reviews-response
- name: GetApiSearchEpisodesResponse
  property_count: 6
  slug: rephonic-com-get-api-search-episodes-response
- name: GetApiSearchPodcastsResponse
  property_count: 8
  slug: rephonic-com-get-api-search-podcasts-response
jsonld:
- class_count: 18
  name: Rephonic Com Context
  property_count: 26
  slug: rephonic-com-context
layout: provider
modified: '2026-11-23'
name: Rephonic
nav: Providers
network: true
overview: 'Rephonic is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Podcasts, Marketing, Data, PR, and Software-as-a-Service.


  The Rephonic catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Rephonic''s developer surface includes authentication, support, engineering blog, getting-started guide, documentation, pricing, and 18 more developer resources.'
plans:
- name: Rephonic Plans Pricing
  plan_count: 3
  slug: rephonic-com-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Rephonic API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: rephonic-com-rules
score:
  band: developing
  composite: 39.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 38.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.52
  coverage:
    artifact_dirs: 21
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 30.1
    developer_ergonomics: 39.5
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.5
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
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Rephonic Authentication
  slug: rephonic-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Rephonic Domain Security
  slug: rephonic-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rephonic-com
tags:
- Podcasts
- Marketing
- Data
- PR
- Software-as-a-Service
website: https://rephonic.com/
---
