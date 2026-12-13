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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: false
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.8
  scored_at: '2026-12-12'
api_count: 2
apis:
- description: SEC EDGAR filings search and data API
  name: Edgar Tools API
  slug: edgar-tools-api-2
- baseURL: https://api.edgar.tools
  baseurl_source: declared
  description: 'edgar.tools API as documented publicly: 21 operations. Contract generated from the documentation by API Evangelist (2026-11-06); not the provider''s own document.'
  name: edgar.tools API
  slug: edgar-tools-api
artifact_total: 14
asyncapis:
- description: ''
  name: Edgar Tools Webhooks
  slug: edgar-tools-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/edgar-tools/plans/edgar-tools-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/edgar-tools-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/edgar-tools/rules/edgar-tools-rules.yml
  title: ''
  type: Spectral
  url: rules/edgar-tools-rules.yml
- group: design
  href: https://artifacts.apis.io/edgar-tools/json-ld/edgar-tools-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/edgar-tools-context.jsonld
- group: design
  href: https://artifacts.apis.io/edgar-tools/vocabulary/edgar-tools-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/edgar-tools-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/edgar-tools/asyncapi/edgar-tools-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/edgar-tools-webhooks.yml
- group: design
  href: https://artifacts.apis.io/edgar-tools/data-model/edgar-tools-data-model.yml
  title: ''
  type: DataModel
  url: data-model/edgar-tools-data-model.yml
- group: operate
  href: https://artifacts.apis.io/edgar-tools/changelog/edgar-tools-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/edgar-tools-changelog.yml
- group: design
  href: https://artifacts.apis.io/edgar-tools/conventions/edgar-tools-conventions.yml
  title: ''
  type: Conventions
  url: conventions/edgar-tools-conventions.yml
- group: auth
  href: https://artifacts.apis.io/edgar-tools/authentication/edgar-tools-authentication.yml
  title: ''
  type: Authentication
  url: authentication/edgar-tools-authentication.yml
- group: design
  href: https://artifacts.apis.io/edgar-tools/conformance/edgar-tools-conformance.yml
  title: ''
  type: Conformance
  url: conformance/edgar-tools-conformance.yml
- group: agent
  href: https://artifacts.apis.io/edgar-tools/llms/edgar-tools-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/edgar-tools-llms.txt
- group: agent
  href: https://artifacts.apis.io/edgar-tools/well-known/edgar-tools-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/edgar-tools-well-known.yml
- group: other
  href: https://artifacts.apis.io/edgar-tools/hosts/edgar-tools-hosts.yml
  title: ''
  type: Hosts
  url: hosts/edgar-tools-hosts.yml
- group: other
  href: https://artifacts.apis.io/edgar-tools/vendors/edgar-tools-vendors.yml
  title: ''
  type: Vendors
  url: vendors/edgar-tools-vendors.yml
- group: build
  href: https://artifacts.apis.io/edgar-tools/packages/edgar-tools-packages.yml
  title: ''
  type: SDKs
  url: packages/edgar-tools-packages.yml
- group: build
  href: https://artifacts.apis.io/edgar-tools/packages/edgar-tools-packages.yml
  title: ''
  type: Packages
  url: packages/edgar-tools-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.edgar.tools/terms
- group: operate
  title: ''
  type: Support
  url: https://app.edgar.tools/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.edgar.tools/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://app.edgar.tools/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://app.edgar.tools/docs/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://app.edgar.tools/docs/quickstart/api
- group: auth
  href: https://artifacts.apis.io/edgar-tools/security/edgar-tools-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/edgar-tools-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://edgar.tools/
- group: docs
  title: ''
  type: Documentation
  url: https://app.edgar.tools/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://app.edgar.tools/pricing
- group: company
  title: ''
  type: Blog
  url: https://app.edgar.tools/blog
- group: start
  title: ''
  type: SignUp
  url: https://app.edgar.tools/signup
coverage:
  checked: '2026-11-06'
  detail: Docs at https://app.edgar.tools/docs are behind Cloudflare bot challenge, requiring a browser to render.
  evidence:
  - status: 403
    url: https://app.edgar.tools/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-06'
description: edgar.tools is an MCP server and web platform for SEC EDGAR filings. Analysts, advisors and developers can ask AI assistants about a company and receive answers directly from the latest filing, with links to the public filing pages. The service offers full‑text search since 2001, XBRL financials, insider trades, 13F holdings, and webhook notifications. Pricing includes a free tier and paid professional and analyst plans.
image: https://www.edgar.tools/images/og/og-default.png
json_schemas:
- name: GetV1AdvisersCrdResponse
  property_count: 20
  slug: edgar-tools-get-v1-advisers-crd-response
- name: GetV1CompaniesCikFilingsResponse
  property_count: 4
  slug: edgar-tools-get-v1-companies-cik-filings-response
- name: GetV1CompaniesIdentifierDisclosuresSearchResponse
  property_count: 6
  slug: edgar-tools-get-v1-companies-identifier-disclosures-search-response
- name: GetV1FilingsCikAccessionnumberResponse
  property_count: 8
  slug: edgar-tools-get-v1-filings-cik-accessionnumber-response
- name: GetV1FilingsFindResponse
  property_count: 8
  slug: edgar-tools-get-v1-filings-find-response
- name: GetV1SearchFullTextResponse
  property_count: 13
  slug: edgar-tools-get-v1-search-full-text-response
jsonld:
- class_count: 20
  name: Edgar Tools Context
  property_count: 60
  slug: edgar-tools-context
layout: provider
modified: '2026-11-06'
name: edgar.tools
nav: Providers
network: true
overview: 'edgar.tools is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Artificial Intelligence, SEC, Data, and MCP.


  The edgar.tools catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  edgar.tools'' developer surface includes changelog, authentication, support, getting-started guide, documentation, pricing, engineering blog, and 21 more developer resources.'
plans:
- name: edgar.tools Plans Pricing
  plan_count: 4
  slug: edgar-tools-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: edgar.tools API Rules
  rule_count: 46
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 5
  slug: edgar-tools-rules
score:
  band: developing
  composite: 43.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 20.6
      score: 21.6
      weight: 0.15
    base: 43.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.26
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.2
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.5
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
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 21.6
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/edgar-tools/edgar-tools-2026-12-08T203237.png
security:
- kind: authentication
  name: edgar.tools Authentication
  slug: edgar-tools-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: edgar.tools Domain Security
  slug: edgar-tools-domain-security
  summary_line: TLSv1.3 · DMARC
slug: edgar-tools
tags:
- Finance
- Artificial Intelligence
- SEC
- Data
- MCP
website: https://edgar.tools/
---
