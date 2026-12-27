---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    event_surface_described: verified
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
  score: 36.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API for publishing to the Microsoft Store, supporting app listing and update operations.
  name: StoreFast API
  slug: storefast-api
- baseURL: https://storefast.app/api/v1
  baseurl_source: declared
  description: StoreFast API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: StoreFast API
  slug: storefast-app-api
artifact_total: 15
asyncapis:
- description: ''
  name: Storefast App Webhooks
  slug: storefast-app-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/storefast-app/plans/storefast-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/storefast-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/storefast-app/rules/storefast-app-rules.yml
  title: ''
  type: Spectral
  url: rules/storefast-app-rules.yml
- group: design
  href: https://artifacts.apis.io/storefast-app/json-ld/storefast-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/storefast-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/storefast-app/vocabulary/storefast-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/storefast-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/storefast-app/asyncapi/storefast-app-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/storefast-app-webhooks.yml
- group: design
  href: https://artifacts.apis.io/storefast-app/data-model/storefast-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/storefast-app-data-model.yml
- group: auth
  href: https://artifacts.apis.io/storefast-app/security/storefast-app-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/storefast-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/storefast-app/authentication/storefast-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/storefast-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/storefast-app/conformance/storefast-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/storefast-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/storefast-app/llms/storefast-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/storefast-app-llms.txt
- group: auth
  href: https://artifacts.apis.io/storefast-app/well-known/storefast-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/storefast-app-security.txt
- group: agent
  href: https://artifacts.apis.io/storefast-app/well-known/storefast-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/storefast-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/storefast-app/hosts/storefast-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/storefast-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/storefast-app/vendors/storefast-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/storefast-app-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://storefast.app/sign-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://storefast.app/changelog
- group: auth
  href: https://artifacts.apis.io/storefast-app/security/storefast-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/storefast-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/storefast-app/security/storefast-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/storefast-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://storefast.app/
- group: docs
  title: ''
  type: Documentation
  url: https://storefast.app/docs
- group: docs
  title: ''
  type: APIReference
  url: https://storefast.app/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://storefast.app/docs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://storefast.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://storefast.app/terms
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://storefast.app/mcp
  - status: 200
    url: https://storefast.app/
  reason: partner-login
  state: gated
created: '2026-11-26'
description: StoreFast provides a unified platform to manage and publish applications on both the Microsoft Store and the Mac App Store. It enables developers to connect their store accounts, upload builds, track downloads, sales, and reviews, and automate release notes. The service offers dashboards, pricing plans, and tools such as a screen ruler for design work, aiming to simplify the multi‑store publishing workflow for Windows and macOS apps.
image: https://storefast.app/og.png
json_schemas:
- name: GetAppsAppidListingResponse
  property_count: 6
  slug: storefast-app-get-apps-appid-listing-response
- name: GetReleasesReleaseidResponse
  property_count: 6
  slug: storefast-app-get-releases-releaseid-response
- name: PatchAppsAppidListingRequest
  property_count: 6
  slug: storefast-app-patch-apps-appid-listing-request
- name: PatchAppsAppidListingResponse
  property_count: 6
  slug: storefast-app-patch-apps-appid-listing-response
- name: PostReleasesReleaseidNotesRequest
  property_count: 6
  slug: storefast-app-post-releases-releaseid-notes-request
- name: PostV10MyApplications9Nblggh4R315SubmissionsResponse
  property_count: 5
  slug: storefast-app-post-v10-my-applications9-nblggh4-r315-submissions-response
jsonld:
- class_count: 27
  name: Storefast App Context
  property_count: 47
  slug: storefast-app-context
layout: provider
modified: '2026-11-26'
name: StoreFast
nav: Providers
network: true
overview: 'StoreFast is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, App Management, Microsoft Store, Mac App Store, and Developer Tools.


  The StoreFast catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  StoreFast''s developer surface includes authentication, changelog, documentation, API reference, getting-started guide, and 19 more developer resources.'
plans:
- name: StoreFast Plans Pricing
  plan_count: 3
  slug: storefast-app-plans-pricing
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: StoreFast API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: storefast-app-rules
score:
  band: developing
  composite: 45.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    base: 42.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.57
  coverage:
    artifact_dirs: 19
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 39.5
    discoverability: 91.1
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.6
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: StoreFast Authentication
  slug: storefast-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: StoreFast Domain Security
  slug: storefast-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: StoreFast Vulnerability Disclosure
  slug: storefast-app-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: storefast-app
tags:
- Company
- App Management
- Microsoft Store
- Mac App Store
- Developer Tools
website: https://storefast.app/
---
