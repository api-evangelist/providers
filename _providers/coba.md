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
  band: agent-aware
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Coba API provides cross‑border payment services as documented in the developer reference.
  name: Coba API
  slug: coba-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/coba/rules/coba-rules.yml
  title: ''
  type: Spectral
  url: rules/coba-rules.yml
- group: design
  href: https://artifacts.apis.io/coba/json-ld/coba-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/coba-context.jsonld
- group: design
  href: https://artifacts.apis.io/coba/vocabulary/coba-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/coba-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/coba/data-model/coba-data-model.yml
  title: ''
  type: DataModel
  url: data-model/coba-data-model.yml
- group: auth
  href: https://artifacts.apis.io/coba/authentication/coba-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coba-authentication.yml
- group: design
  href: https://artifacts.apis.io/coba/conformance/coba-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coba-conformance.yml
- group: agent
  href: https://artifacts.apis.io/coba/llms/coba-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coba-llms.txt
- group: agent
  href: https://artifacts.apis.io/coba/well-known/coba-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coba-well-known.yml
- group: other
  href: https://artifacts.apis.io/coba/hosts/coba-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coba-hosts.yml
- group: other
  href: https://artifacts.apis.io/coba/vendors/coba-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coba-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.coba.ai/terminos.html
- group: operate
  title: ''
  type: Support
  url: https://support.coba.ai/portal/sign_in
- group: company
  title: ''
  type: Blog
  url: https://blog.coba.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.coba.ai/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.coba.ai/
- group: auth
  href: https://artifacts.apis.io/coba/security/coba-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coba-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.coba.ai
created: '2026-12-14'
description: Coba provides cross‑border payment and financial infrastructure services, enabling businesses to move money between the United States and Mexico quickly and securely. Their platform offers banking payouts, API‑driven payments, and tools such as Pouch, Ferry, and Trust to automate FX, ACH, and SPEI transactions. Coba aims to make international payments as seamless as software, supporting fintechs and platforms with multi‑currency accounts, embedded finance, and compliance features.
image: https://www.coba.ai/images/og-image-homepage.png
jsonld:
- class_count: 17
  name: Coba Context
  property_count: 50
  slug: coba-context
layout: provider
modified: '2026-12-14'
name: Coba
nav: Providers
network: true
overview: 'Coba is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Fintech, and Cross-Border.


  The Coba catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Coba''s developer surface includes authentication, support, engineering blog, getting-started guide, documentation, and 12 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Coba API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: coba-rules
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 19.5
      score: 13.7
      weight: 0.15
    base: 22.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.76
  coverage:
    artifact_dirs: 17
    catalog_earned: 43.8
    catalog_earned_first_party: 0.0
    catalog_gap: 71.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 19.4
    developer_ergonomics: 39.5
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 21.8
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
    score: 13.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Coba Authentication
  slug: coba-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Coba Domain Security
  slug: coba-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: coba
tags:
- Company
- Payments
- Fintech
- Cross-Border
website: https://www.coba.ai
---
