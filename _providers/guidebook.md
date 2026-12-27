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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Guidebook Open API provides REST endpoints for managing guides, sessions, locations, and other campus app resources.
  name: Guidebook API
  slug: guidebook-api-2
- baseURL: https://builder.guidebook.com
  baseurl_source: declared
  description: Guidebook API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-03); not the provider's own document.
  name: Guidebook API
  slug: guidebook-api
artifact_total: 13
common:
- group: design
  href: https://artifacts.apis.io/guidebook/rules/guidebook-rules.yml
  title: ''
  type: Spectral
  url: rules/guidebook-rules.yml
- group: design
  href: https://artifacts.apis.io/guidebook/json-ld/guidebook-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/guidebook-context.jsonld
- group: design
  href: https://artifacts.apis.io/guidebook/vocabulary/guidebook-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/guidebook-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/guidebook/data-model/guidebook-data-model.yml
  title: ''
  type: DataModel
  url: data-model/guidebook-data-model.yml
- group: design
  href: https://artifacts.apis.io/guidebook/conformance/guidebook-conformance.yml
  title: ''
  type: Conformance
  url: conformance/guidebook-conformance.yml
- group: auth
  href: https://artifacts.apis.io/guidebook/well-known/guidebook-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/guidebook-support-security.txt
- group: agent
  href: https://artifacts.apis.io/guidebook/well-known/guidebook-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/guidebook-well-known.yml
- group: other
  href: https://artifacts.apis.io/guidebook/hosts/guidebook-hosts.yml
  title: ''
  type: Hosts
  url: hosts/guidebook-hosts.yml
- group: other
  href: https://artifacts.apis.io/guidebook/vendors/guidebook-vendors.yml
  title: ''
  type: Vendors
  url: vendors/guidebook-vendors.yml
- group: build
  href: https://artifacts.apis.io/guidebook/packages/guidebook-packages.yml
  title: ''
  type: SDKs
  url: packages/guidebook-packages.yml
- group: build
  href: https://artifacts.apis.io/guidebook/packages/guidebook-packages.yml
  title: ''
  type: Packages
  url: packages/guidebook-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.guidebook.com/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://support.guidebook.com/en-us/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.guidebook.com/
- group: auth
  title: ''
  type: Security
  url: https://www.guidebook.com/legal/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.guidebook.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.guidebook.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.guidebook.com/press
- group: other
  title: ''
  type: Leadership
  url: https://www.guidebook.com/team
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.guidebook.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.guidebook.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.guidebook.com/tags/member-onboarding
- group: docs
  title: ''
  type: Documentation
  url: https://developer.guidebook.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Guidebook
- group: auth
  href: https://artifacts.apis.io/guidebook/security/guidebook-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/guidebook-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/guidebook/security/guidebook-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/guidebook-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.guidebook.com/
coverage:
  checked: '2026-12-03'
  detail: Developer portal renders API reference as HTML without a machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://developer.guidebook.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-02'
description: Guidebook provides a campus and event app platform for higher education institutions, enabling schools to build custom mobile apps that foster community, streamline event management, and improve student engagement. The platform offers tools for event registration, campus tours, student affairs, admissions, and alumni outreach, all configurable without code. Guidebook helps universities create branded experiences, collect data, and enhance communication across campus life.
json_schemas:
- name: GetOpenApiV11CustomListItemsCustomlistitemidResponse
  property_count: 14
  slug: guidebook-get-open-api-v11-custom-list-items-customlistitemid-response
- name: PatchOpenApiV11CustomListItemsCustomlistitemidResponse
  property_count: 14
  slug: guidebook-patch-open-api-v11-custom-list-items-customlistitemid-response
- name: PostOpenApiV11LinksRequest
  property_count: 10
  slug: guidebook-post-open-api-v11-links-request
- name: PostOpenApiV11LinksResponse
  property_count: 15
  slug: guidebook-post-open-api-v11-links-response
- name: PostOpenApiV11MenuItemsRequest
  property_count: 8
  slug: guidebook-post-open-api-v11-menu-items-request
- name: PostOpenApiV11SessionsRequest
  property_count: 7
  slug: guidebook-post-open-api-v11-sessions-request
jsonld:
- class_count: 61
  name: Guidebook Context
  property_count: 63
  slug: guidebook-context
layout: provider
modified: '2026-12-02'
name: Guidebook
nav: Providers
network: true
overview: 'Guidebook is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Mobile App, Campus, Event Management, and Higher ED.


  The Guidebook catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Guidebook''s developer surface includes support, pricing, changelog, engineering blog, getting-started guide, documentation, and 21 more developer resources.'
random_paper: 33
rate_limits:
- limit_count: 0
  name: Guidebook Rate Limits
  slug: guidebook-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Guidebook API Rules
  rule_count: 38
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 3
  slug: guidebook-rules
score:
  band: thin
  composite: 38.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.22
      facet: regulatory
      mean: 18.4
      score: 26.5
      weight: 0.15
    base: 37.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.35
  coverage:
    artifact_dirs: 20
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 35.6
    contract_quality: 30.1
    developer_ergonomics: 34.9
    discoverability: 76.8
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.3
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
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/guidebook/guidebook-2026-12-08T213552.png
security:
- kind: domain-security
  name: Guidebook Domain Security
  slug: guidebook-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Guidebook Vulnerability Disclosure
  slug: guidebook-vulnerability-disclosure
  summary_line: no policy recorded
slug: guidebook
tags:
- Education
- Mobile App
- Campus
- Event Management
- Higher ED
website: https://www.guidebook.com/
---
