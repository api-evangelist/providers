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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Human Design Hub offers free chart calculation and analysis tools via a public API.
  name: Human Design Hub API
  slug: human-design-hub-api
- baseURL: https://api.humandesignhub.app
  baseurl_source: declared
  description: 'Human Design Hub API as documented publicly: 19 operations. Contract generated from the documentation by API Evangelist (2026-11-11); not the provider''s own document.'
  name: Human Design Hub API
  slug: humandesignhub-app-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/humandesignhub-app/plans/humandesignhub-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/humandesignhub-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/humandesignhub-app/rules/humandesignhub-app-rules.yml
  title: ''
  type: Spectral
  url: rules/humandesignhub-app-rules.yml
- group: design
  href: https://artifacts.apis.io/humandesignhub-app/json-ld/humandesignhub-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/humandesignhub-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/humandesignhub-app/vocabulary/humandesignhub-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/humandesignhub-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/humandesignhub-app/data-model/humandesignhub-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/humandesignhub-app-data-model.yml
- group: auth
  href: https://artifacts.apis.io/humandesignhub-app/authentication/humandesignhub-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/humandesignhub-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/humandesignhub-app/conformance/humandesignhub-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/humandesignhub-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/humandesignhub-app/llms/humandesignhub-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/humandesignhub-app-llms.txt
- group: other
  href: https://artifacts.apis.io/humandesignhub-app/hosts/humandesignhub-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/humandesignhub-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/humandesignhub-app/vendors/humandesignhub-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/humandesignhub-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://humandesignhub.app/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://humandesignhub.app/en/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://humandesignhub.app/en/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://humandesignhub.app/ar/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://humandesignhub.app/en/docs/mcp
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.humandesignhub.app</p
- group: docs
  title: ''
  type: APIReference
  url: https://humandesignhub.app/llms-full.txt
- group: auth
  href: https://artifacts.apis.io/humandesignhub-app/security/humandesignhub-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/humandesignhub-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://humandesignhub.app/
coverage:
  checked: '2026-11-11'
  detail: Home page returns HTML and no machine‑readable OpenAPI spec despite probing common spec URLs.
  evidence:
  - status: 200
    url: https://humandesignhub.app/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-11'
description: Human Design Hub offers free chart calculation and analysis tools based on the Human Design system. Users can generate personal charts, composite compatibility, group penta analysis, and transit calculations. The service bridges ancient wisdom with modern technology to help individuals navigate life with precision and purpose.
image: https://humandesignhub.app/og-image.png
json_schemas:
- name: PostV2SimpleBodygraphRequest
  property_count: 1
  slug: humandesignhub-app-post-v2-simple-bodygraph-request
jsonld:
- class_count: 1
  name: Humandesignhub App Context
  property_count: 1
  slug: humandesignhub-app-context
layout: provider
modified: '2026-11-11'
name: Human Design Hub
nav: Providers
network: true
overview: 'Human Design Hub is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Human Design, Charts, Astrology, and Personal Development.


  The Human Design Hub catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Human Design Hub''s developer surface includes authentication, pricing, documentation, getting-started guide, API reference, and 14 more developer resources.'
plans:
- name: Human Design Hub Plans Pricing
  plan_count: 4
  slug: humandesignhub-app-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Human Design Hub API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: humandesignhub-app-rules
score:
  band: thin
  composite: 33.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 32.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.08
  coverage:
    artifact_dirs: 19
    catalog_earned: 55.2
    catalog_earned_first_party: 12.0
    catalog_gap: 59.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 21.2
    developer_ergonomics: 44.2
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 33.1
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
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/humandesignhub-app/humandesignhub-app-2026-12-08T215411.png
security:
- kind: authentication
  name: Human Design Hub Authentication
  slug: humandesignhub-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Human Design Hub Domain Security
  slug: humandesignhub-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: humandesignhub-app
tags:
- Human Design
- Charts
- Astrology
- Personal Development
website: https://humandesignhub.app/
---
