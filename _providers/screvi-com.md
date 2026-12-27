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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 31.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Read and write your Screvi highlights, saved articles, sources, and tags over a REST API.
  name: Screvi Public API
  slug: screvi-public-api
- description: 'Screvi API as documented publicly: 24 operations. Contract generated from the documentation by API Evangelist (2026-11-24); not the provider''s own document.'
  name: Screvi API
  slug: screvi-com-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/screvi-com/plans/screvi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/screvi-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/screvi-com/rules/screvi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/screvi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/screvi-com/json-ld/screvi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/screvi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/screvi-com/vocabulary/screvi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/screvi-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/screvi-com/data-model/screvi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/screvi-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/screvi-com/changelog/screvi-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/screvi-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/screvi-com/authentication/screvi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/screvi-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/screvi-com/conformance/screvi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/screvi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/screvi-com/llms/screvi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/screvi-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/screvi-com/well-known/screvi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/screvi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/screvi-com/hosts/screvi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/screvi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/screvi-com/vendors/screvi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/screvi-com-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://app.screvi.com/register
- group: operate
  title: ''
  type: Roadmap
  url: https://screvi.com/roadmap
- group: operate
  title: ''
  type: ChangeLog
  url: https://screvi.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://screvi.com/docs/getting-started/what-is-screvi
- group: docs
  title: ''
  type: APIReference
  url: https://api.screvi.com/api/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/screvi
- group: auth
  href: https://artifacts.apis.io/screvi-com/security/screvi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/screvi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://screvi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://screvi.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://screvi.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://screvi.com/blog
- group: operate
  title: ''
  type: Support
  url: https://screvi.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://screvi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://screvi.com/privacy
coverage:
  checked: '2026-11-24'
  detail: API documentation is served as a JavaScript-rendered page with a markdown source, but no machine‑readable OpenAPI spec is provided.
  evidence:
  - status: 200
    url: https://screvi.com/docs/api/public-api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-23'
description: Screvi offers a Highlights Manager and Read‑it‑Later app that consolidates highlights from Kindle, Kobo, Apple Books, PDFs, web articles, newsletters, YouTube, and Twitter. Users can capture, organize, and review their reading insights with spaced‑repetition, AI‑powered search, and integrations to Notion, Obsidian, and Claude. The service provides unlimited highlights, cross‑device syncing, and a free 14‑day trial with no credit card required. Pricing starts at $6.99/month or $59.99/year, with a lifetime plan for $299. Screvi emphasizes data privacy, allowing users to export their library in HTML or Markdown and delete their account at any time.
image: https://screvi.com/api/og-image?title=Highlights+Manager+%26+Read-it-Later+App
json_schemas:
- name: GetApiV1HighlightsResponse
  property_count: 2
  slug: screvi-com-get-api-v1-highlights-response
- name: PatchArticlesIdRequest
  property_count: 6
  slug: screvi-com-patch-articles-id-request
- name: PatchSourcesIdRequest
  property_count: 4
  slug: screvi-com-patch-sources-id-request
- name: PostHighlightsBulkRequest
  property_count: 1
  slug: screvi-com-post-highlights-bulk-request
- name: PostHighlightsRequest
  property_count: 6
  slug: screvi-com-post-highlights-request
- name: PostSourcesRequest
  property_count: 5
  slug: screvi-com-post-sources-request
jsonld:
- class_count: 16
  name: Screvi Com Context
  property_count: 20
  slug: screvi-com-context
layout: provider
modified: '2026-11-23'
name: Screvi
nav: Providers
network: true
overview: 'Screvi is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Highlights, Read-it-Later, Productivity, Artificial Intelligence, and Cross-Device.


  The Screvi catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Screvi''s developer surface includes changelog, authentication, signup flow, getting-started guide, API reference, documentation, pricing, and 19 more developer resources.'
plans:
- name: Screvi Plans Pricing
  plan_count: 3
  slug: screvi-com-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Screvi API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: screvi-com-rules
score:
  band: thin
  composite: 38.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 38.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.88
  coverage:
    artifact_dirs: 21
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 46.5
    discoverability: 64.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.9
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
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Screvi Authentication
  slug: screvi-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Screvi Domain Security
  slug: screvi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: screvi-com
tags:
- Highlights
- Read-it-Later
- Productivity
- Artificial Intelligence
- Cross-Device
website: https://screvi.com/
---
