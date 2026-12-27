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
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: documented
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
  score: 35.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Finbar provides a REST API and MCP to access its AI-powered financial analyst platform, enabling programmatic access to actions available in the Finbar app.
  name: Finbar API
  slug: finbar-api-2
- baseURL: https://api.finbar.com
  baseurl_source: declared
  description: Finbar API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-16); not the provider's own document.
  name: Finbar API
  slug: finbar-api
artifact_total: 13
common:
- group: design
  href: https://artifacts.apis.io/finbar/rules/finbar-rules.yml
  title: ''
  type: Spectral
  url: rules/finbar-rules.yml
- group: design
  href: https://artifacts.apis.io/finbar/json-ld/finbar-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/finbar-context.jsonld
- group: design
  href: https://artifacts.apis.io/finbar/vocabulary/finbar-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/finbar-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/finbar/data-model/finbar-data-model.yml
  title: ''
  type: DataModel
  url: data-model/finbar-data-model.yml
- group: design
  href: https://artifacts.apis.io/finbar/conventions/finbar-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/finbar-conventions.yml
- group: design
  href: https://artifacts.apis.io/finbar/conventions/finbar-conventions.yml
  title: ''
  type: Conventions
  url: conventions/finbar-conventions.yml
- group: auth
  href: https://artifacts.apis.io/finbar/authentication/finbar-authentication.yml
  title: ''
  type: Authentication
  url: authentication/finbar-authentication.yml
- group: design
  href: https://artifacts.apis.io/finbar/conformance/finbar-conformance.yml
  title: ''
  type: Conformance
  url: conformance/finbar-conformance.yml
- group: agent
  href: https://artifacts.apis.io/finbar/llms/finbar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/finbar-llms.txt
- group: auth
  href: https://artifacts.apis.io/finbar/well-known/finbar-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/finbar-security.txt
- group: agent
  href: https://artifacts.apis.io/finbar/well-known/finbar-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/finbar-well-known.yml
- group: other
  href: https://artifacts.apis.io/finbar/hosts/finbar-hosts.yml
  title: ''
  type: Hosts
  url: hosts/finbar-hosts.yml
- group: other
  href: https://artifacts.apis.io/finbar/vendors/finbar-vendors.yml
  title: ''
  type: Vendors
  url: vendors/finbar-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://finbar.com/terms
- group: operate
  title: ''
  type: Support
  url: https://finbar.com/help
- group: auth
  title: ''
  type: Security
  url: https://finbar.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://finbar.com/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.finbar.com/api-mcp/api
- group: docs
  title: ''
  type: Documentation
  url: https://docs.finbar.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.finbar.com`
- group: auth
  href: https://artifacts.apis.io/finbar/security/finbar-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/finbar-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/finbar/security/finbar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finbar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://finbar.com
coverage:
  checked: '2026-12-16'
  detail: Finbar's API documentation is public but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract could be retrieved; attempts to fetch common spec URLs returned 403 authentication errors.
  evidence:
  - status: 403
    url: https://api.finbar.com/openapi.json
  - status: 403
    url: https://api.finbar.com/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: Finbar provides an AI-powered financial analyst platform that helps investment teams automate research, analyze earnings calls, SEC filings, and Excel models. It enables users to build fleets of AI agents to monitor portfolios, generate insights, and streamline market research, delivering actionable intelligence for better investment decisions.
json_schemas:
- name: GetDataV1EntitiesEntityidResponse
  property_count: 10
  slug: finbar-get-data-v1-entities-entityid-response
- name: GetDataV1EntitiesEntityidWikiResponse
  property_count: 4
  slug: finbar-get-data-v1-entities-entityid-wiki-response
- name: GetDataV1EntitiesResponse
  property_count: 5
  slug: finbar-get-data-v1-entities-response
- name: PostDataV1WikiSearchRequest
  property_count: 3
  slug: finbar-post-data-v1-wiki-search-request
- name: PostWorkersV1FeedbackRequest
  property_count: 5
  slug: finbar-post-workers-v1-feedback-request
- name: PostWorkersV1PluginsEmailConfirmRequest
  property_count: 1
  slug: finbar-post-workers-v1-plugins-email-confirm-request
jsonld:
- class_count: 11
  name: Finbar Context
  property_count: 27
  slug: finbar-context
layout: provider
modified: '2026-12-16'
name: Finbar
nav: Providers
network: true
overview: 'Finbar is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Finance, Investment, and Analytics.


  The Finbar catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Finbar''s developer surface includes authentication, support, getting-started guide, documentation, and 19 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Finbar API Rules
  rule_count: 45
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 1
  slug: finbar-rules
score:
  band: thin
  composite: 33.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.33
      facet: regulatory
      mean: 15.1
      score: 30.6
      weight: 0.15
    base: 30.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.27
  coverage:
    artifact_dirs: 18
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 46.5
    discoverability: 71.4
    operational_transparency: 9.5
  previous_composite: 33.3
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
    score: 30.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Finbar Authentication
  slug: finbar-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Finbar Domain Security
  slug: finbar-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Finbar Vulnerability Disclosure
  slug: finbar-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: finbar
tags:
- Company
- Artificial Intelligence
- Finance
- Investment
- Analytics
website: https://finbar.com
---
