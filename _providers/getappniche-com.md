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
    agent_skills: verified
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API provides access to app store intelligence data such as revenue, downloads, ASO keywords, and ad insights.
  name: GetAppNiche API
  slug: getappniche-api
- baseURL: https://api.getappniche.com
  baseurl_source: declared
  description: 'GetAppNiche API as documented publicly: 7 operations. Contract generated from the documentation by API Evangelist (2026-11-09); not the provider''s own document.'
  name: GetAppNiche API
  slug: getappniche-com-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/getappniche-com/capabilities/getappniche-com-capability-edges.yml
  title: GetAppNiche Business Capability Map
  type: CapabilityMap
  url: capabilities/getappniche-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/getappniche-com/plans/getappniche-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getappniche-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getappniche-com/rules/getappniche-com-rules.yml
  title: ''
  type: Spectral
  url: rules/getappniche-com-rules.yml
- group: design
  href: https://artifacts.apis.io/getappniche-com/json-ld/getappniche-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getappniche-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/getappniche-com/vocabulary/getappniche-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getappniche-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/getappniche-com/data-model/getappniche-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getappniche-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/getappniche-com/conventions/getappniche-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/getappniche-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/getappniche-com/authentication/getappniche-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getappniche-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/getappniche-com/conformance/getappniche-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getappniche-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getappniche-com/llms/getappniche-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getappniche-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/getappniche-com/well-known/getappniche-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getappniche-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getappniche-com/hosts/getappniche-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getappniche-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getappniche.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getappniche.com/privacy
- group: start
  title: ''
  type: Login
  url: https://app.getappniche.com/auth/signin
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getappniche-com
- group: start
  title: ''
  type: GettingStarted
  url: https://getappniche.com/docs/api-quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.getappniche.com</span
- group: docs
  title: ''
  type: APIReference
  url: https://getappniche.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/getappniche-com/security/getappniche-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getappniche-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getappniche.com/
- group: docs
  title: ''
  type: Documentation
  url: https://getappniche.com/docs
- group: docs
  title: ''
  type: Guides
  url: https://getappniche.com/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://getappniche.com/#pricing
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/getappniche-com/aso-skills
coverage:
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, or gRPC specs were found.
  evidence:
  - status: 404
    url: https://api.getappniche.com/openapi.json
  - status: 404
    url: https://api.getappniche.com/openapi.yaml
  - status: 404
    url: https://api.getappniche.com/swagger.json
  - status: 404
    url: https://api.getappniche.com/v1/openapi.json
  - status: 404
    url: https://api.getappniche.com/api-docs
  - status: 404
    url: https://api.getappniche.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: GetAppNiche provides app store intelligence, offering revenue and download estimates for over 3.6M apps across Apple App Store and Google Play, ASO keyword analysis, ad and creator insights, and API access for indie founders and marketers. It aims to help users discover profitable app niches with data-driven tools and affordable pricing.
image: https://getappniche.com/og-default.png
json_schemas:
- name: GetApiV1AppsAppidResponse
  property_count: 10
  slug: getappniche-com-get-api-v1-apps-appid-response
- name: GetResponse
  property_count: 5
  slug: getappniche-com-get-response
jsonld:
- class_count: 2
  name: Getappniche Com Context
  property_count: 14
  slug: getappniche-com-context
layout: provider
modified: '2026-11-09'
name: GetAppNiche
nav: Providers
network: true
overview: 'GetAppNiche is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include App Intelligence, Market Research, Mobile App, ASO, and Data Analytics.


  The GetAppNiche catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GetAppNiche''s developer surface includes authentication, getting-started guide, API reference, documentation, pricing, and 20 more developer resources.'
plans:
- name: GetAppNiche Plans Pricing
  plan_count: 3
  slug: getappniche-com-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: GetAppNiche API Rules
  rule_count: 42
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 1
  slug: getappniche-com-rules
score:
  band: thin
  composite: 39.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 38.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.23
  coverage:
    artifact_dirs: 21
    catalog_earned: 71.8
    catalog_earned_first_party: 12.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 50.5
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 39.2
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
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getappniche-com/getappniche-com-2026-12-08T211947.png
security:
- kind: authentication
  name: GetAppNiche Authentication
  slug: getappniche-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: GetAppNiche Domain Security
  slug: getappniche-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: getappniche-com
tags:
- App Intelligence
- Market Research
- Mobile App
- ASO
- Data Analytics
website: https://getappniche.com/
---
