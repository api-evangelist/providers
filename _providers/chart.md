---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 32.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.trychart.com
  baseurl_source: declared
  description: Chart API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-14); not the provider's own document.
  name: Chart API
  slug: chart-api
artifact_total: 12
asyncapis:
- description: ''
  name: Chart Webhooks
  slug: chart-webhooks
common:
- group: design
  href: https://artifacts.apis.io/chart/rules/chart-rules.yml
  title: ''
  type: Spectral
  url: rules/chart-rules.yml
- group: design
  href: https://artifacts.apis.io/chart/json-ld/chart-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/chart-context.jsonld
- group: design
  href: https://artifacts.apis.io/chart/vocabulary/chart-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/chart-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/chart/asyncapi/chart-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/chart-webhooks.yml
- group: design
  href: https://artifacts.apis.io/chart/data-model/chart-data-model.yml
  title: ''
  type: DataModel
  url: data-model/chart-data-model.yml
- group: operate
  href: https://artifacts.apis.io/chart/changelog/chart-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/chart-changelog.yml
- group: auth
  href: https://artifacts.apis.io/chart/authentication/chart-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chart-authentication.yml
- group: design
  href: https://artifacts.apis.io/chart/lifecycle/chart-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/chart-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/chart/conformance/chart-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chart-conformance.yml
- group: agent
  href: https://artifacts.apis.io/chart/llms/chart-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chart-llms.txt
- group: other
  href: https://artifacts.apis.io/chart/a2a/chart-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/chart-a2a.yml
- group: agent
  href: https://artifacts.apis.io/chart/well-known/chart-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chart-well-known.yml
- group: other
  href: https://artifacts.apis.io/chart/hosts/chart-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chart-hosts.yml
- group: other
  href: https://artifacts.apis.io/chart/vendors/chart-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chart-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trychart.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://chartapi.statuspage.io
- group: start
  title: ''
  type: SignUp
  url: https://auth.trychart.com/sign-up
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trychart.com/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.trychart.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.trychart.com/developer/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.trychart.com/overview/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://developer.trychart.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.trychart.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/chart/security/chart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chart-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trychart.com
coverage:
  checked: '2026-12-14'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's hosts.
  evidence:
  - status: 404
    url: https://api.trychart.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-13'
description: Chart provides instant, real‑time access to verified tax transcripts and financial records from the IRS, enabling fintech companies and financial institutions to integrate comprehensive tax data into their products. The platform offers a SaaS solution that aggregates, normalizes, and delivers tax information via APIs, supporting compliance, risk assessment, and customer onboarding workflows.
image: https://cdn.prod.website-files.com/6728f37b87875a1caf64b0e4/672a0a0b81c9f23a2681b4a7_webclip.avif
json_schemas:
- name: GetAuthTaxPayerIdTokenResponse
  property_count: 7
  slug: chart-get-auth-tax-payer-id-token-response
- name: GetIntrospectResponse
  property_count: 4
  slug: chart-get-introspect-response
- name: PostAuthTokenResponse
  property_count: 3
  slug: chart-post-auth-token-response
- name: PostClientLinksRequest
  property_count: 2
  slug: chart-post-client-links-request
- name: PostProvidersIrsF8821UnsignedRequest
  property_count: 5
  slug: chart-post-providers-irs-f8821-unsigned-request
- name: PostProvidersIrsF8821UnsignedResponse
  property_count: 2
  slug: chart-post-providers-irs-f8821-unsigned-response
jsonld:
- class_count: 17
  name: Chart Context
  property_count: 25
  slug: chart-context
layout: provider
modified: '2026-12-13'
name: Chart
nav: Providers
network: true
overview: 'Chart is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Tax Data, and Real-Time.


  The Chart catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Chart''s developer surface includes changelog, authentication, signup flow, getting-started guide, documentation, API reference, and 19 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Chart API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: chart-rules
score:
  band: thin
  composite: 38.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.01
      facet: regulatory
      mean: 15.1
      score: 21.8
      weight: 0.15
    base: 37.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.82
  coverage:
    artifact_dirs: 20
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 35.2
    developer_ergonomics: 48.8
    discoverability: 64.3
    operational_transparency: 35.7
  previous_composite: 38.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Chart Authentication
  slug: chart-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Chart Domain Security
  slug: chart-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: chart
tags:
- Company
- Fintech
- Tax Data
- Real-Time
website: https://trychart.com
---
