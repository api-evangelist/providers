---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
api_count: 1
apis:
- description: 'Kamaan API as documented publicly: 10 operations. Contract generated from the documentation by API Evangelist (2026-11-13); not the provider''s own document.'
  name: Kamaan API
  slug: kamaan-io-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/kamaan-io/plans/kamaan-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kamaan-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kamaan-io/rules/kamaan-io-rules.yml
  title: ''
  type: Spectral
  url: rules/kamaan-io-rules.yml
- group: design
  href: https://artifacts.apis.io/kamaan-io/json-ld/kamaan-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kamaan-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/kamaan-io/vocabulary/kamaan-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kamaan-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kamaan-io/data-model/kamaan-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kamaan-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/kamaan-io/conformance/kamaan-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kamaan-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kamaan-io/llms/kamaan-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kamaan-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/kamaan-io/well-known/kamaan-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kamaan-io-security.txt
- group: agent
  href: https://artifacts.apis.io/kamaan-io/well-known/kamaan-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kamaan-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/kamaan-io/hosts/kamaan-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kamaan-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/kamaan-io/vendors/kamaan-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kamaan-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kamaan.io/terms
- group: operate
  title: ''
  type: Support
  url: https://support.kamaan.io/
- group: auth
  title: ''
  type: Security
  url: https://kamaan.io/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kamaan.io/privacy
- group: start
  title: ''
  type: Login
  url: https://kamaan.io/dashboard/auth/login
- group: docs
  title: ''
  type: Documentation
  url: https://kamaan.io/docs
- group: company
  title: ''
  type: Blog
  url: https://kamaan.io/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://kamaan.io/docs/mcp
- group: auth
  href: https://artifacts.apis.io/kamaan-io/security/kamaan-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kamaan-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kamaan-io/security/kamaan-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kamaan-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kamaan.io/
coverage:
  checked: '2026-11-13'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://kamaan.io/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-13'
description: Kamaan provides a unified support inbox, help center, and blog for every product, consolidating support emails into a single, AI‑assisted workflow. Users can draft replies, automate spam filtering, and manage multi‑product support with customizable rules. The platform offers a REST API for read‑only content retrieval and an MCP server for AI‑driven interactions, enabling seamless integration into websites and applications. Features include auto‑translation, multi‑site publishing, AI‑generated drafts, and extensive analytics, all accessible via a secure dashboard and comprehensive documentation.
image: https://kamaan.io/og-image.png
json_schemas:
- name: GetApiV1SitesListResponse
  property_count: 2
  slug: kamaan-io-get-api-v1-sites-list-response
- name: GetApiV1SitesSiteidArticlesArticleidFetchResponse
  property_count: 2
  slug: kamaan-io-get-api-v1-sites-siteid-articles-articleid-fetch-response
- name: GetApiV1SitesSiteidArticlesArticleidTranslationsTheResponse
  property_count: 3
  slug: kamaan-io-get-api-v1-sites-siteid-articles-articleid-translations-the-response
- name: GetApiV1SitesSiteidArticlesBySlugSlugFetchResponse
  property_count: 2
  slug: kamaan-io-get-api-v1-sites-siteid-articles-by-slug-slug-fetch-response
- name: GetApiV1SitesSiteidArticlesListResponse
  property_count: 3
  slug: kamaan-io-get-api-v1-sites-siteid-articles-list-response
- name: GetApiV1SitesSiteidDetailsResponse
  property_count: 2
  slug: kamaan-io-get-api-v1-sites-siteid-details-response
jsonld:
- class_count: 6
  name: Kamaan Io Context
  property_count: 8
  slug: kamaan-io-context
layout: provider
modified: '2026-11-13'
name: Kamaan
nav: Providers
network: true
overview: 'Kamaan is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Support Inbox, Help Center, Blog CMS, Multi‑product Support, and Translation.


  The Kamaan catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kamaan''s developer surface includes support, documentation, engineering blog, getting-started guide, and 18 more developer resources.'
plans:
- name: Kamaan Plans Pricing
  plan_count: 14
  slug: kamaan-io-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Kamaan API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: kamaan-io-rules
score:
  band: thin
  composite: 37.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 35.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.57
  coverage:
    artifact_dirs: 20
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 23.9
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.6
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
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kamaan-io/kamaan-io-2026-12-08T222356.png
security:
- kind: domain-security
  name: Kamaan Domain Security
  slug: kamaan-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Kamaan Vulnerability Disclosure
  slug: kamaan-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: kamaan-io
tags:
- Support Inbox
- Help Center
- Blog CMS
- Multi‑product Support
- Translation
website: https://kamaan.io/
---
