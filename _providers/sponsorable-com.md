---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    pagination_ratio: false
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
  score: 31.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for accessing Sponsorable's podcast sponsorship database, as documented at the API Reference.
  name: Sponsorable API
  slug: sponsorable-api
- baseURL: https://app.sponsorable.com
  baseurl_source: declared
  description: Sponsorable API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider's own document.
  name: Sponsorable API
  slug: sponsorable-com-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/sponsorable-com/plans/sponsorable-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sponsorable-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sponsorable-com/rules/sponsorable-com-rules.yml
  title: ''
  type: Spectral
  url: rules/sponsorable-com-rules.yml
- group: design
  href: https://artifacts.apis.io/sponsorable-com/json-ld/sponsorable-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sponsorable-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/sponsorable-com/vocabulary/sponsorable-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sponsorable-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sponsorable-com/data-model/sponsorable-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sponsorable-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/sponsorable-com/conventions/sponsorable-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sponsorable-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/sponsorable-com/authentication/sponsorable-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sponsorable-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/sponsorable-com/conformance/sponsorable-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sponsorable-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sponsorable-com/llms/sponsorable-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sponsorable-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/sponsorable-com/well-known/sponsorable-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sponsorable-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/sponsorable-com/hosts/sponsorable-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sponsorable-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sponsorable-com/vendors/sponsorable-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sponsorable-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.sponsorable.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sponsorable
- group: auth
  href: https://artifacts.apis.io/sponsorable-com/security/sponsorable-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sponsorable-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sponsorable.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://sponsorable.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://sponsorable.com/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://sponsorable.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://sponsorable.com/docs/tutorials/find-sponsors
- group: operate
  title: ''
  type: Support
  url: https://sponsorable.com/contact
- group: company
  title: ''
  type: Blog
  url: https://sponsorable.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://sponsorable.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sponsorable.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sponsorable.com/privacy
coverage:
  checked: '2026-11-26'
  detail: API documentation is provided as HTML pages without a machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contract.
  evidence:
  - status: 200
    url: https://sponsorable.com/docs/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: Sponsorable provides a searchable database of podcast sponsorship opportunities, connecting podcasters with brands and agencies. Users can explore over 230,000 sponsors, filter by category, size, and recent activity, and access contact details including email and LinkedIn. The platform offers tools for managing sponsorship projects, discovering new clients, and automating outreach, supported by comprehensive API access for integration into marketing workflows.
image: https://sponsorable.com/_astro/og-image.0_4PPWzY.png
json_schemas:
- name: GetApiV1CategoriesSlugResponse
  property_count: 3
  slug: sponsorable-com-get-api-v1-categories-slug-response
- name: GetApiV1PodcastsPodcastidResponse
  property_count: 3
  slug: sponsorable-com-get-api-v1-podcasts-podcastid-response
- name: GetApiV1PodcastsResponse
  property_count: 2
  slug: sponsorable-com-get-api-v1-podcasts-response
- name: GetApiV1SponsorsDomainResponse
  property_count: 4
  slug: sponsorable-com-get-api-v1-sponsors-domain-response
- name: PostApiV1ListsListidItemsRequest
  property_count: 2
  slug: sponsorable-com-post-api-v1-lists-listid-items-request
- name: PostApiV1SponsorsDomainContactsContactidRevealResponse
  property_count: 2
  slug: sponsorable-com-post-api-v1-sponsors-domain-contacts-contactid-reveal-response
jsonld:
- class_count: 14
  name: Sponsorable Com Context
  property_count: 20
  slug: sponsorable-com-context
layout: provider
modified: '2026-11-25'
name: Sponsorable
nav: Providers
network: true
overview: 'Sponsorable is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Podcasts, Sponsorship, Marketing, and Database.


  The Sponsorable catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sponsorable''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 18 more developer resources.'
plans:
- name: Sponsorable Plans Pricing
  plan_count: 2
  slug: sponsorable-com-plans-pricing
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Sponsorable API Rules
  rule_count: 45
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 2
  slug: sponsorable-com-rules
score:
  band: thin
  composite: 38.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 37.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.53
  coverage:
    artifact_dirs: 21
    catalog_earned: 60.8
    catalog_earned_first_party: 8.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 55.8
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.5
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
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Sponsorable Authentication
  slug: sponsorable-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Sponsorable Domain Security
  slug: sponsorable-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sponsorable-com
tags:
- Podcasts
- Sponsorship
- Marketing
- Database
website: https://sponsorable.com/
---
