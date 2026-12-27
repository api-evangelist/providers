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
    cli: three_quarters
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
  score: 34.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Harvv API as documented publicly: 9 operations. Contract generated from the documentation by API Evangelist (2026-11-11); not the provider''s own document.'
  name: Harvv API
  slug: harvv-com-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/harvv-com/plans/harvv-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/harvv-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/harvv-com/rules/harvv-com-rules.yml
  title: ''
  type: Spectral
  url: rules/harvv-com-rules.yml
- group: design
  href: https://artifacts.apis.io/harvv-com/json-ld/harvv-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/harvv-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/harvv-com/vocabulary/harvv-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/harvv-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/harvv-com/data-model/harvv-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/harvv-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/harvv-com/cli/harvv-com-cli.yml
  title: ''
  type: CLI
  url: cli/harvv-com-cli.yml
- group: design
  href: https://artifacts.apis.io/harvv-com/conventions/harvv-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/harvv-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/harvv-com/authentication/harvv-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/harvv-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/harvv-com/conformance/harvv-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/harvv-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/harvv-com/llms/harvv-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/harvv-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/harvv-com/well-known/harvv-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/harvv-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/harvv-com/hosts/harvv-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/harvv-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/harvv-com/packages/harvv-com-packages.yml
  title: ''
  type: SDKs
  url: packages/harvv-com-packages.yml
- group: build
  href: https://artifacts.apis.io/harvv-com/packages/harvv-com-packages.yml
  title: ''
  type: Packages
  url: packages/harvv-com-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://harvv.com/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://harvv.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://harvv.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://harvv.com/pricing
- group: start
  title: ''
  type: Login
  url: https://harvv.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://harvv.com/docs/claude-skill/harvv-setup.skill
- group: docs
  title: ''
  type: Documentation
  url: https://docs.harvv.com/
- group: auth
  href: https://artifacts.apis.io/harvv-com/security/harvv-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/harvv-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://harvv.com/
coverage:
  checked: '2026-11-11'
  detail: Documentation page https://harvv.com/docs returns HTML with no machine‑readable OpenAPI, AsyncAPI, GraphQL or other contract.
  evidence:
  - status: 200
    url: https://harvv.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: Harvv provides website behavior analytics powered by AI models like Claude and ChatGPT. It monitors real user interactions, reports broken experiences, costs, and suggests fixes via Slack, Claude, or ChatGPT. The service offers free audits, a signup for a free trial, and integrates with calendars for demos. It emphasizes zero personal data collection and aims to help online stores and sites improve usability.
image: https://harvv.com/og-cover-v5.png
json_schemas:
- name: GetV1SitesIdFrictionResponse
  property_count: 3
  slug: harvv-com-get-v1-sites-id-friction-response
- name: GetV1SitesResponse
  property_count: 1
  slug: harvv-com-get-v1-sites-response
- name: PostCustomerApiKeysRequest
  property_count: 1
  slug: harvv-com-post-customer-api-keys-request
- name: PostMcpRequest
  property_count: 4
  slug: harvv-com-post-mcp-request
- name: PostMcpResponse
  property_count: 4
  slug: harvv-com-post-mcp-response
- name: PostV1OutcomesRequest
  property_count: 4
  slug: harvv-com-post-v1-outcomes-request
jsonld:
- class_count: 6
  name: Harvv Com Context
  property_count: 15
  slug: harvv-com-context
layout: provider
modified: '2026-11-10'
name: Harvv
nav: Providers
network: true
overview: 'Harvv is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Behavioral Analytics, Website Analytics, Session Analysis, and dead‑click detection.


  The Harvv catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Harvv''s developer surface includes CLI, authentication, pricing, getting-started guide, documentation, and 18 more developer resources.'
plans:
- name: Harvv Plans Pricing
  plan_count: 2
  slug: harvv-com-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Harvv API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: harvv-com-rules
score:
  band: thin
  composite: 38.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 15.1
      score: 26.7
      weight: 0.15
    base: 36.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.45
  coverage:
    artifact_dirs: 22
    catalog_earned: 60.8
    catalog_earned_first_party: 8.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 48.8
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 38.4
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
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/harvv-com/harvv-com-2026-12-08T213941.png
security:
- kind: authentication
  name: Harvv Authentication
  slug: harvv-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Harvv Domain Security
  slug: harvv-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: harvv-com
tags:
- Behavioral Analytics
- Website Analytics
- Session Analysis
- dead‑click detection
website: https://harvv.com/
---
