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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    operation_distinctiveness: na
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 16.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Plasma API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-14); not the provider's own document.
  name: Plasma API
  slug: plasma-api
artifact_total: 8
common:
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.plasma.org/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/plasma/plans/plasma-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/plasma-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/plasma/rules/plasma-rules.yml
  title: ''
  type: Spectral
  url: rules/plasma-rules.yml
- group: design
  href: https://artifacts.apis.io/plasma/json-ld/plasma-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/plasma-context.jsonld
- group: design
  href: https://artifacts.apis.io/plasma/vocabulary/plasma-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/plasma-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/plasma/data-model/plasma-data-model.yml
  title: ''
  type: DataModel
  url: data-model/plasma-data-model.yml
- group: auth
  href: https://artifacts.apis.io/plasma/security/plasma-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/plasma-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/plasma/conformance/plasma-conformance.yml
  title: ''
  type: Conformance
  url: conformance/plasma-conformance.yml
- group: agent
  href: https://artifacts.apis.io/plasma/llms/plasma-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/plasma-llms.txt
- group: other
  href: https://artifacts.apis.io/plasma/a2a/plasma-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/plasma-a2a.yml
- group: auth
  href: https://artifacts.apis.io/plasma/well-known/plasma-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/plasma-security.txt
- group: auth
  href: https://artifacts.apis.io/plasma/well-known/plasma-plasma-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/plasma-plasma-security.txt
- group: auth
  href: https://artifacts.apis.io/plasma/well-known/plasma-beta-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/plasma-beta-security.txt
- group: agent
  href: https://artifacts.apis.io/plasma/well-known/plasma-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/plasma-well-known.yml
- group: other
  href: https://artifacts.apis.io/plasma/hosts/plasma-hosts.yml
  title: ''
  type: Hosts
  url: hosts/plasma-hosts.yml
- group: other
  href: https://artifacts.apis.io/plasma/vendors/plasma-vendors.yml
  title: ''
  type: Vendors
  url: vendors/plasma-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.plasma.org/terms-of-service
- group: company
  title: ''
  type: Blog
  url: https://www.plasma.org/company/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.plasma.org/docs/node-operators/setup-and-configuration/overview
- group: auth
  href: https://artifacts.apis.io/plasma/security/plasma-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/plasma-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/plasma/security/plasma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plasma-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://plasma.org
- group: docs
  title: ''
  type: Documentation
  url: https://www.plasma.org/docs/get-started/introduction/start-here
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.plasma.org/docs
created: '2026-12-14'
description: Plasma is a financial technology company offering a global neobank platform with a stablecoin-backed card and multi‑currency accounts. It provides personal and business membership tiers, enabling borderless payments, low‑fee foreign exchange, lounge access, and crypto‑linked rewards across 150+ countries. The service combines traditional banking features with blockchain‑based stablecoin transactions, targeting frequent travelers, digital nomads, and crypto‑savvy consumers seeking seamless cross‑border financial services.
image: https://www.plasma.org/og/en/home.png
json_schemas:
- name: PostRequest
  property_count: 4
  slug: plasma-post-request
- name: PostResponse
  property_count: 3
  slug: plasma-post-response
jsonld:
- class_count: 2
  name: Plasma Context
  property_count: 5
  slug: plasma-context
layout: provider
modified: '2026-12-14'
name: Plasma
nav: Providers
network: true
overview: 'Plasma is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Neobank, Stablecoins, and Payments.


  The Plasma catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Plasma''s developer surface includes engineering blog, getting-started guide, documentation, and 21 more developer resources.'
plans:
- name: Plasma Plans Pricing
  plan_count: 3
  slug: plasma-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: Plasma API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: plasma-rules
score:
  band: thin
  composite: 32.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 20.4
      score: 22.2
      weight: 0.15
    base: 31.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.96
  coverage:
    artifact_dirs: 18
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 21.1
    developer_ergonomics: 32.6
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 22.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Plasma Domain Security
  slug: plasma-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Plasma Vulnerability Disclosure
  slug: plasma-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: plasma
tags:
- Company
- Fintech
- Neobank
- Stablecoins
- Payments
- Cryptocurrency
website: https://plasma.org
---
