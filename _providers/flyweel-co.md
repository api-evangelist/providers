---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
    operation_distinctiveness: na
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
  score: 25.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Flyweel advertising finance platform API
  name: Flyweel API
  slug: flyweel-api
- baseURL: https://api.flyweel.co
  baseurl_source: declared
  description: 'Flyweel API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: Flyweel API
  slug: flyweel-co-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/flyweel-co/plans/flyweel-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flyweel-co-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/flyweel-co/rules/flyweel-co-rules.yml
  title: ''
  type: Spectral
  url: rules/flyweel-co-rules.yml
- group: design
  href: https://artifacts.apis.io/flyweel-co/json-ld/flyweel-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flyweel-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/flyweel-co/vocabulary/flyweel-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flyweel-co-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/flyweel-co/data-model/flyweel-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flyweel-co-data-model.yml
- group: design
  href: https://artifacts.apis.io/flyweel-co/conformance/flyweel-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flyweel-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flyweel-co/llms/flyweel-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flyweel-co-llms.txt
- group: auth
  href: https://artifacts.apis.io/flyweel-co/well-known/flyweel-co-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/flyweel-co-app-security.txt
- group: auth
  href: https://artifacts.apis.io/flyweel-co/well-known/flyweel-co-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/flyweel-co-api-security.txt
- group: agent
  href: https://artifacts.apis.io/flyweel-co/well-known/flyweel-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flyweel-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/flyweel-co/hosts/flyweel-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flyweel-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/flyweel-co/vendors/flyweel-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flyweel-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.flyweel.co/terms-of-service
- group: start
  title: ''
  type: SignUp
  url: https://signup.flyweel.co/?variant=control
- group: operate
  title: ''
  type: Roadmap
  url: https://www.flyweel.co/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.flyweel.co/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.flyweel.co/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.flyweel.co/press
- group: docs
  title: ''
  type: Documentation
  url: https://www.flyweel.co/docs
- group: company
  title: ''
  type: Blog
  url: https://www.flyweel.co/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.flyweel.co/faq
- group: auth
  href: https://artifacts.apis.io/flyweel-co/security/flyweel-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flyweel-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flyweel.co/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://flyweel.co/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.flyweel.co/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-08'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://www.flyweel.co/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-08'
description: Flyweel provides an advertising finance platform that offers performance capital cards, debit cards and automated invoice reconciliation for businesses that spend on digital ads. The service is aimed at enterprise and B2B SaaS companies, lead sellers, affiliate marketers, financial services firms, law firms, home‑service providers, health‑and‑wellness providers, and education or coaching organizations.
image: https://www.flyweel.co/images/og-image.png
json_schemas:
- name: PostFunctionsV1McpServerMcpRequest
  property_count: 3
  slug: flyweel-co-post-functions-v1-mcp-server-mcp-request
jsonld:
- class_count: 1
  name: Flyweel Co Context
  property_count: 3
  slug: flyweel-co-context
layout: provider
modified: '2026-11-08'
name: Flyweel
nav: Providers
network: true
overview: 'Flyweel is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Advertising Finance, Capital Cards, Debit Cards, Invoice Reconciliation, and Enterprise Saas.


  The Flyweel catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Flyweel''s developer surface includes signup flow, pricing, documentation, engineering blog, getting-started guide, and 20 more developer resources.'
plans:
- name: Flyweel Plans Pricing
  plan_count: 4
  slug: flyweel-co-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Flyweel API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: flyweel-co-rules
score:
  band: thin
  composite: 35.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.1
      facet: regulatory
      mean: 19.5
      score: 20.2
      weight: 0.15
    base: 35.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.82
  coverage:
    artifact_dirs: 19
    catalog_earned: 60.2
    catalog_earned_first_party: 12.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 21.2
    developer_ergonomics: 29.5
    discoverability: 76.8
    operational_transparency: 14.3
  previous_composite: 35.8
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
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flyweel-co/flyweel-co-2026-12-08T210247.png
security:
- kind: domain-security
  name: Flyweel Domain Security
  slug: flyweel-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flyweel-co
tags:
- Advertising Finance
- Capital Cards
- Debit Cards
- Invoice Reconciliation
- Enterprise Saas
website: https://flyweel.co/
---
