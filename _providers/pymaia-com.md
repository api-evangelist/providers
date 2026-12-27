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
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API reference for Pymaia platform
  name: Pymaia API
  slug: pymaia-api
- baseURL: https://api.pymaia.com
  baseurl_source: declared
  description: 'Pymaia API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-11-22); not the provider''s own document.'
  name: Pymaia API
  slug: pymaia-com-api
artifact_total: 10
common:
- group: design
  href: https://artifacts.apis.io/pymaia-com/rules/pymaia-com-rules.yml
  title: ''
  type: Spectral
  url: rules/pymaia-com-rules.yml
- group: design
  href: https://artifacts.apis.io/pymaia-com/json-ld/pymaia-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pymaia-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/pymaia-com/vocabulary/pymaia-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pymaia-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pymaia-com/data-model/pymaia-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pymaia-com-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://pymaia.com/seguridad
- group: auth
  href: https://artifacts.apis.io/pymaia-com/authentication/pymaia-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pymaia-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/pymaia-com/conformance/pymaia-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pymaia-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pymaia-com/llms/pymaia-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pymaia-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/pymaia-com/well-known/pymaia-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pymaia-com-security.txt
- group: auth
  href: https://artifacts.apis.io/pymaia-com/well-known/pymaia-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pymaia-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/pymaia-com/well-known/pymaia-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pymaia-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pymaia-com/hosts/pymaia-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pymaia-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pymaia-com/vendors/pymaia-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pymaia-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pymaia.com/terminos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pymaia.com/privacidad
- group: start
  title: ''
  type: Login
  url: https://pymaia.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://help.pymaia.com/developers/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://help.pymaia.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.pymaia.com</code
- group: auth
  href: https://artifacts.apis.io/pymaia-com/security/pymaia-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pymaia-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pymaia-com/security/pymaia-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pymaia-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pymaia.com/
coverage:
  checked: '2026-11-22'
  detail: API documentation page renders via JavaScript, no machine‑readable OpenAPI spec found.
  evidence:
  - status: 200
    url: https://help.pymaia.com/developers/api/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-22'
description: Pymaia is an AI‑powered marketing platform for e‑commerce brands and agencies in LATAM. It connects ads, stores and marketplaces across more than 35 platforms, aggregates data, and provides over 200 growth playbooks that agents can execute with human approval. Plans range from a free tier to enterprise, with pricing in local currencies.
image: https://pymaia.com/og/inicio.png
json_schemas:
- name: GetApiV1ToolsResponse
  property_count: 1
  slug: pymaia-com-get-api-v1-tools-response
- name: PostApiV1ToolRequest
  property_count: 1
  slug: pymaia-com-post-api-v1-tool-request
- name: PostApiV1ToolResponse
  property_count: 3
  slug: pymaia-com-post-api-v1-tool-response
jsonld:
- class_count: 3
  name: Pymaia Com Context
  property_count: 5
  slug: pymaia-com-context
layout: provider
modified: '2026-11-22'
name: Pymaia
nav: Providers
network: true
overview: 'Pymaia is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Marketing, E-Commerce, Latin America, and Automation.


  The Pymaia catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pymaia''s developer surface includes authentication, getting-started guide, documentation, and 19 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Pymaia API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: pymaia-com-rules
score:
  band: thin
  composite: 32.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    base: 30.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.39
  coverage:
    artifact_dirs: 17
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 37.2
    discoverability: 75.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.4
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
security:
- kind: authentication
  name: Pymaia Authentication
  slug: pymaia-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Pymaia Domain Security
  slug: pymaia-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Pymaia Vulnerability Disclosure
  slug: pymaia-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: pymaia-com
tags:
- Artificial Intelligence
- Marketing
- E-Commerce
- Latin America
- Automation
website: https://pymaia.com/
---
