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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: fxCalc Agentic Access
  operation_count: 8
  slug: fxcalc-agentic-access
  summary_line: 8 operations
api_count: 1
apis:
- description: FOREX data API providing real-time rates, currency conversion, charts and widgets.
  name: FXCalc FOREX API
  slug: fxcalc-forex-api
- baseURL: https://api.fxcalc.com/v1
  baseurl_source: declared
  description: The Exchange API from fxCalc, for exchange.
  name: fxCalc Exchange API
  slug: fxcalc-exchange-api
- baseURL: https://api.fxcalc.com/v1
  baseurl_source: declared
  description: The Health API from fxCalc, for health.
  name: fxCalc Health API
  slug: fxcalc-health-api
- baseURL: https://api.fxcalc.com/v1
  baseurl_source: declared
  description: The Quote API from fxCalc, for quote.
  name: fxCalc Quote API
  slug: fxcalc-quote-api
- baseURL: https://api.fxcalc.com/v1
  baseurl_source: declared
  description: The Symbol API from fxCalc, for symbol.
  name: fxCalc Symbol API
  slug: fxcalc-symbol-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/fxcalc/agentic-access/fxcalc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fxcalc-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/fxcalc/rules/fxcalc-rules.yml
  title: ''
  type: Spectral
  url: rules/fxcalc-rules.yml
- group: design
  href: https://artifacts.apis.io/fxcalc/json-ld/fxcalc-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fxcalc-context.jsonld
- group: design
  href: https://artifacts.apis.io/fxcalc/vocabulary/fxcalc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fxcalc-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fxcalc/data-model/fxcalc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fxcalc-data-model.yml
- group: design
  href: https://artifacts.apis.io/fxcalc/errors/fxcalc-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fxcalc-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fxcalc/conformance/fxcalc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fxcalc-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fxcalc/llms/fxcalc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fxcalc-llms.txt
- group: agent
  href: https://artifacts.apis.io/fxcalc/well-known/fxcalc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fxcalc-well-known.yml
- group: other
  href: https://artifacts.apis.io/fxcalc/hosts/fxcalc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fxcalc-hosts.yml
- group: other
  href: https://artifacts.apis.io/fxcalc/vendors/fxcalc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fxcalc-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fxcalc.com/privacy/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://fxcalc.com/developers/
- group: auth
  href: https://artifacts.apis.io/fxcalc/scopes/fxcalc-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/fxcalc-scopes.yml
- group: auth
  href: https://artifacts.apis.io/fxcalc/authentication/fxcalc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fxcalc-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fxcalc/security/fxcalc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fxcalc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fxcalc.com
- group: docs
  title: ''
  type: Documentation
  url: https://api.fxcalc.com
- group: docs
  title: ''
  type: APIReference
  url: https://api.fxcalc.com
- group: company
  title: ''
  type: Blog
  url: https://blog.fxcalc.com
created: '2026-12-04'
description: fxCalc provides real-time foreign exchange rates, currency conversion tools, interactive charts, and embeddable widgets for websites. Their API offers programmatic access to up-to-date forex data, enabling developers to integrate currency conversion, rate lookups, and market visualizations into applications. The platform also includes a developer portal with documentation, example code, and support resources, aiming to make foreign exchange information clear and accessible for both consumers and businesses.
image: https://fxcalc.com/social/fxcalc.png
jsonld:
- class_count: 1
  name: Fxcalc Context
  property_count: 1
  slug: fxcalc-context
layout: provider
modified: '2026-12-04'
name: fxCalc
nav: Providers
network: true
overview: 'fxCalc publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Exchange API, Health API, Quote API, and 2 more. Tagged areas include Finance, Currency, Data, and Conversion.


  The fxCalc catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  fxCalc''s developer surface includes authentication, documentation, API reference, engineering blog, and 16 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: fxCalc API Rules
  rule_count: 46
  severity_counts:
    error: 41
    hint: 0
    info: 4
    warn: 1
  slug: fxcalc-rules
scopes:
- name: fxCalc Scopes
  scope_count: 1
  slug: fxcalc-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: thin
  composite: 33.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 32.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.7
  coverage:
    artifact_dirs: 24
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 51.1
    developer_ergonomics: 39.5
    discoverability: 71.4
    operational_transparency: 0.0
  previous_composite: 33.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 20.0
      total: 5
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/fxcalc/fxcalc-2026-12-08T211150.png
security:
- kind: authentication
  name: fxCalc Authentication
  slug: fxcalc-authentication
  summary_line: apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: fxCalc Domain Security
  slug: fxcalc-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fxcalc
tags:
- Finance
- Currency
- Data
- Conversion
website: https://fxcalc.com
---
