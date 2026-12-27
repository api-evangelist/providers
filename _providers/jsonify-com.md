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
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://factory.jsonify.com
  baseurl_source: declared
  description: 'Jsonify API as documented publicly: 8 operations. Contract generated from the documentation by API Evangelist (2026-11-13); not the provider''s own document.'
  name: Jsonify API
  slug: jsonify-com-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/jsonify-com/plans/jsonify-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jsonify-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/jsonify-com/rules/jsonify-com-rules.yml
  title: ''
  type: Spectral
  url: rules/jsonify-com-rules.yml
- group: design
  href: https://artifacts.apis.io/jsonify-com/json-ld/jsonify-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/jsonify-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/jsonify-com/vocabulary/jsonify-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jsonify-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/jsonify-com/data-model/jsonify-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/jsonify-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/jsonify-com/cli/jsonify-com-cli.yml
  title: ''
  type: CLI
  url: cli/jsonify-com-cli.yml
- group: auth
  href: https://artifacts.apis.io/jsonify-com/authentication/jsonify-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jsonify-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/jsonify-com/conformance/jsonify-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jsonify-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/jsonify-com/llms/jsonify-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jsonify-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/jsonify-com/well-known/jsonify-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/jsonify-com-security.txt
- group: auth
  href: https://artifacts.apis.io/jsonify-com/well-known/jsonify-com-jsonify-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/jsonify-com-jsonify-security.txt
- group: agent
  href: https://artifacts.apis.io/jsonify-com/well-known/jsonify-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jsonify-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/jsonify-com/hosts/jsonify-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jsonify-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/jsonify-com/vendors/jsonify-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jsonify-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.jsonify.com/legal/terms
- group: auth
  title: ''
  type: Security
  url: https://www.jsonify.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jsonify.com/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.jsonify.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.jsonify.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.jsonify.com/docs/getting-started/first-pipeline
- group: docs
  title: ''
  type: Documentation
  url: https://docs.jsonify.com/
- group: auth
  href: https://artifacts.apis.io/jsonify-com/security/jsonify-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/jsonify-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/jsonify-com/security/jsonify-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jsonify-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jsonify.com/
coverage:
  checked: '2026-11-13'
  detail: Documentation is served as HTML pages without a machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://www.jsonify.com/docs/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-13'
description: Jsonify provides AI‑powered data pipelines that read websites, documents and apps, verify each row, and deliver reliable structured datasets on schedule. Users can build custom pipelines via a web UI, ChatGPT or Claude plugins, and integrate results into their workflows. The platform offers free tier with 100 rows per month, enterprise solutions, and a marketplace of public datasets. Jsonify emphasizes data quality, automatic repair, and compliance with source terms.
image: https://www.jsonify.com/assets/images/social-preview-headline.png
json_schemas:
- name: GetApiIngestMarketint009RunsMrun00000361Response
  property_count: 4
  slug: jsonify-com-get-api-ingest-marketint009-runs-mrun00000361-response
- name: GetApiIngestMarketint009RunsMrun00000361ResultsMarketdata02R
  property_count: 13
  slug: jsonify-com-get-api-ingest-marketint009-runs-mrun00000361-results-marketdata02-r
- name: GetApiServeResponse
  property_count: 8
  slug: jsonify-com-get-api-serve-response
- name: PostApiIngestIngestidResponse
  property_count: 4
  slug: jsonify-com-post-api-ingest-ingestid-response
- name: PostApiIngestRequest
  property_count: 1
  slug: jsonify-com-post-api-ingest-request
- name: PostApiIngestResponse
  property_count: 5
  slug: jsonify-com-post-api-ingest-response
jsonld:
- class_count: 6
  name: Jsonify Com Context
  property_count: 20
  slug: jsonify-com-context
layout: provider
modified: '2026-11-13'
name: Jsonify
nav: Providers
network: true
overview: 'Jsonify is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Data, Artificial Intelligence, Automation, Datasets, and Software-as-a-Service.


  The Jsonify catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Jsonify''s developer surface includes CLI, authentication, pricing, engineering blog, getting-started guide, documentation, and 18 more developer resources.'
plans:
- name: Jsonify Plans Pricing
  plan_count: 8
  slug: jsonify-com-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Jsonify API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: jsonify-com-rules
score:
  band: thin
  composite: 38.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    base: 36.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.75
  coverage:
    artifact_dirs: 22
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 34.9
    discoverability: 83.9
    operational_transparency: 9.5
  previous_composite: 38.7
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
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jsonify-com/jsonify-com-2026-12-08T222044.png
security:
- kind: authentication
  name: Jsonify Authentication
  slug: jsonify-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Jsonify Domain Security
  slug: jsonify-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Jsonify Vulnerability Disclosure
  slug: jsonify-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: jsonify-com
tags:
- Data
- Artificial Intelligence
- Automation
- Datasets
- Software-as-a-Service
website: https://jsonify.com/
---
