---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API reference for Fintoc's payments platform, covering payments, accounts, webhooks, and more.
  name: Fintoc API
  slug: fintoc-api-2
- baseURL: https://api.fintoc.com
  baseurl_source: declared
  description: Fintoc API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-16); not the provider's own document.
  name: Fintoc API
  slug: fintoc-api
artifact_total: 9
common:
- group: design
  href: https://artifacts.apis.io/fintoc/rules/fintoc-rules.yml
  title: ''
  type: Spectral
  url: rules/fintoc-rules.yml
- group: design
  href: https://artifacts.apis.io/fintoc/json-ld/fintoc-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fintoc-context.jsonld
- group: design
  href: https://artifacts.apis.io/fintoc/vocabulary/fintoc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fintoc-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fintoc/data-model/fintoc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fintoc-data-model.yml
- group: operate
  href: https://artifacts.apis.io/fintoc/changelog/fintoc-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fintoc-changelog.yml
- group: design
  href: https://artifacts.apis.io/fintoc/conventions/fintoc-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fintoc-conventions.yml
- group: auth
  href: https://artifacts.apis.io/fintoc/authentication/fintoc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fintoc-authentication.yml
- group: design
  href: https://artifacts.apis.io/fintoc/conformance/fintoc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fintoc-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fintoc/llms/fintoc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fintoc-llms.txt
- group: agent
  href: https://artifacts.apis.io/fintoc/well-known/fintoc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fintoc-well-known.yml
- group: other
  href: https://artifacts.apis.io/fintoc/hosts/fintoc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fintoc-hosts.yml
- group: other
  href: https://artifacts.apis.io/fintoc/vendors/fintoc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fintoc-vendors.yml
- group: build
  href: https://artifacts.apis.io/fintoc/packages/fintoc-packages.yml
  title: ''
  type: SDKs
  url: packages/fintoc-packages.yml
- group: build
  href: https://artifacts.apis.io/fintoc/packages/fintoc-packages.yml
  title: ''
  type: Packages
  url: packages/fintoc-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fintoc-com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.fintoc.com/guides/business-accounts/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.fintoc.com/changelog
- group: auth
  href: https://artifacts.apis.io/fintoc/security/fintoc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fintoc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fintoc.com/cl
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fintoc.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.fintoc.com/api/fintoc-api/introduction
- group: company
  title: ''
  type: Blog
  url: https://www.fintoc.com/cl/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fintoc.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fintoc.com/cl/legal/terminos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fintoc.com/cl/legal/politica-de-privacidad
coverage:
  checked: '2026-12-16'
  detail: Docs require login redirect, no machine‑readable OpenAPI spec is publicly accessible.
  evidence:
  - status: 302
    url: https://docs.fintoc.com/openapi.json
  reason: partner-login
  state: gated
created: '2026-12-16'
description: Fintoc provides a payments platform and API for businesses in Chile, enabling online payments, recurring billing, and financial automation. The service integrates with local banks, supports multiple payment methods, and offers tools for subscription management, fraud prevention, and reporting, helping companies scale revenue and streamline cash flow.
image: https://9zjwe62qxerp8z8t.public.blob.vercel-storage.com/og/og-default.webp
json_schemas:
- name: GetV1AccountsIdMovementsResponse
  property_count: 2
  slug: fintoc-get-v1-accounts-id-movements-response
- name: GetV2TransfersResponse
  property_count: 2
  slug: fintoc-get-v2-transfers-response
- name: PostV1ChargesRequest
  property_count: 4
  slug: fintoc-post-v1-charges-request
jsonld:
- class_count: 3
  name: Fintoc Context
  property_count: 6
  slug: fintoc-context
layout: provider
modified: '2026-12-16'
name: Fintoc
nav: Providers
network: true
overview: 'Fintoc is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Fintech, Chile, and B2B.


  The Fintoc catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fintoc''s developer surface includes changelog, authentication, getting-started guide, documentation, API reference, engineering blog, and 19 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Fintoc API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: fintoc-rules
score:
  band: thin
  composite: 33.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.06
      facet: regulatory
      mean: 19.5
      score: 19.9
      weight: 0.15
    base: 33.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.66
  coverage:
    artifact_dirs: 20
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 48.8
    discoverability: 75.0
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - chile
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 33.7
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
    regime: Payments
    regime_id: payments
    score: 19.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Fintoc Authentication
  slug: fintoc-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Fintoc Domain Security
  slug: fintoc-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: fintoc
tags:
- Company
- Payments
- Fintech
- Chile
- B2B
website: https://www.fintoc.com/cl
---
