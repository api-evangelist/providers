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
api_count: 1
apis:
- description: 'Bond (fan / shade bridge) API as documented publicly: 23 operations. Contract generated from the documentation by API Evangelist (2026-10-28); not the provider''s own document.'
  name: Bond (fan / shade bridge) API
  slug: bond-home-api
artifact_total: 10
common:
- group: design
  href: https://artifacts.apis.io/bond-home/rules/bond-home-rules.yml
  title: ''
  type: Spectral
  url: rules/bond-home-rules.yml
- group: design
  href: https://artifacts.apis.io/bond-home/json-ld/bond-home-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bond-home-context.jsonld
- group: design
  href: https://artifacts.apis.io/bond-home/vocabulary/bond-home-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bond-home-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/bond-home/data-model/bond-home-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bond-home-data-model.yml
- group: design
  href: https://artifacts.apis.io/bond-home/conformance/bond-home-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bond-home-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bond-home/llms/bond-home-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bond-home-llms.txt
- group: other
  href: https://artifacts.apis.io/bond-home/hosts/bond-home-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bond-home-hosts.yml
- group: other
  href: https://artifacts.apis.io/bond-home/vendors/bond-home-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bond-home-vendors.yml
- group: build
  href: https://artifacts.apis.io/bond-home/packages/bond-home-packages.yml
  title: ''
  type: SDKs
  url: packages/bond-home-packages.yml
- group: build
  href: https://artifacts.apis.io/bond-home/packages/bond-home-packages.yml
  title: ''
  type: Packages
  url: packages/bond-home-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://bondhome.io/register/
- group: operate
  title: ''
  type: ChangeLog
  url: https://bondhome.io/whats-new/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.zendesk.com/documentation/developer-tools/getting-started/getting-a-trial-or-sponsored-account-for-development/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bondhome
- group: auth
  href: https://artifacts.apis.io/bond-home/security/bond-home-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bond-home-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bondhome.io/
- group: docs
  title: ''
  type: Documentation
  url: https://olibra.zendesk.com/hc/en-us/articles/360055398992--APP-Setting-up-your-device-with-the-Bond-Home-application
- group: operate
  title: ''
  type: Support
  url: https://olibra.zendesk.com/hc/en-us
- group: company
  title: ''
  type: Newsroom
  url: https://bondhome.io/newsroom/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bondhome.io/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bondhome.io/terms-and-conditions/
- group: commercial
  href: https://artifacts.apis.io/bond-home/terms/bond-home-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bond-home-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bond-home/eligibility/bond-home-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bond-home-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/bond-home/data-license/bond-home-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bond-home-data-license.yml
coverage:
  checked: '2026-10-28'
  detail: Documentation is provided via Zendesk articles without a machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://olibra.zendesk.com/hc/en-us/articles/360055398992--APP-Setting-up-your-device-with-the-Bond-Home-application
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: Bond, powered by Olibra, creates smart‑home solutions that connect often‑overlooked appliances such as ceiling fans, fireplaces, and window shades. Their platform lets users control these devices via voice assistants, mobile apps, and automation routines, aiming to make home environments more meaningful, durable, and energy‑efficient. The company focuses on intuitive design, reliable hardware integration, and expanding the ecosystem of connected home products.
image: https://bondhome.io/wp-content/uploads/2020/04/bond-fb.png
json_schemas:
- name: GetApiSunshineObjectsRecordsResourceidRelationshipsRelations
  property_count: 7
  slug: bond-home-get-api-sunshine-objects-records-resourceid-relationships-relations
- name: GetApiV2UserProfilesResponse
  property_count: 1
  slug: bond-home-get-api-v2-user-profiles-response
- name: PostApiSunshineObjectsRecordsRequest
  property_count: 6
  slug: bond-home-post-api-sunshine-objects-records-request
- name: PostApiSunshineObjectsTypesRequest
  property_count: 11
  slug: bond-home-post-api-sunshine-objects-types-request
- name: PostApiV2UserProfilesEventsRequest
  property_count: 12
  slug: bond-home-post-api-v2-user-profiles-events-request
- name: PostApiV2UsersUseridEventsRequest
  property_count: 11
  slug: bond-home-post-api-v2-users-userid-events-request
jsonld:
- class_count: 28
  name: Bond Home Context
  property_count: 45
  slug: bond-home-context
layout: provider
modified: '2026-10-28'
name: Bond (fan / shade bridge)
nav: Providers
network: true
overview: 'Bond (fan / shade bridge) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Smart Home, IoT, Home Automation, and Connectivity.


  The Bond (fan / shade bridge) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Bond (fan / shade bridge)''s developer surface includes signup flow, changelog, getting-started guide, documentation, support, and 19 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Bond (fan / shade bridge) API Rules
  rule_count: 12
  severity_counts:
    error: 9
    hint: 0
    info: 2
    warn: 1
  slug: bond-home-rules
score:
  band: thin
  composite: 34.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 34.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.04
  coverage:
    artifact_dirs: 21
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 32.6
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 34.0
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
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bond-home/bond-home-2026-11-03T122200.png
security:
- kind: domain-security
  name: Bond (fan / shade bridge) Domain Security
  slug: bond-home-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bond-home
tags:
- Company
- Smart Home
- IoT
- Home Automation
- Connectivity
website: https://bondhome.io/
---
