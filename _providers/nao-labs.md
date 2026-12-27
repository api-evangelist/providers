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
- description: GraphQL API for nao Labs compliance services.
  name: nao Labs GraphQL API
  slug: nao-labs-graphql-api
- description: nao Labs API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-23); not the provider's own document.
  name: nao Labs API
  slug: nao-labs-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/nao-labs/vendors/nao-labs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nao-labs-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/nao-labs/plans/nao-labs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nao-labs-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nao-labs/rules/nao-labs-rules.yml
  title: ''
  type: Spectral
  url: rules/nao-labs-rules.yml
- group: design
  href: https://artifacts.apis.io/nao-labs/json-ld/nao-labs-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nao-labs-context.jsonld
- group: design
  href: https://artifacts.apis.io/nao-labs/vocabulary/nao-labs-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nao-labs-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nao-labs/data-model/nao-labs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nao-labs-data-model.yml
- group: auth
  href: https://artifacts.apis.io/nao-labs/authentication/nao-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nao-labs-authentication.yml
- group: design
  href: https://artifacts.apis.io/nao-labs/conformance/nao-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nao-labs-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nao-labs/llms/nao-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nao-labs-llms.txt
- group: other
  href: https://artifacts.apis.io/nao-labs/a2a/nao-labs-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/nao-labs-a2a.yml
- group: agent
  href: https://artifacts.apis.io/nao-labs/well-known/nao-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nao-labs-well-known.yml
- group: other
  href: https://artifacts.apis.io/nao-labs/hosts/nao-labs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nao-labs-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getnao.io/security/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getnao.io/security/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://getnao.io/pricing/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getnao
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.getnao.io/nao-agent/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getnao.io/
- group: auth
  href: https://artifacts.apis.io/nao-labs/security/nao-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nao-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getnao.io/
created: '2026-12-23'
description: nao Labs develops an open-source analytics agent called nao, enabling teams to chat with data across Slack, Microsoft Teams, WhatsApp, and other platforms. The platform provides self‑hosted, Apache‑licensed software for building live dashboards, data apps, and slide decks, with optional cloud offerings for teams needing managed services. Founded in 2024 and backed by Y‑Combinator, nao Labs operates from Paris and San Francisco, focusing on agentic business intelligence and contextual data control.
image: https://getnao.io/img/og-home.png
json_schemas:
- name: PostApiAutomationsAutomationidRunResponse
  property_count: 3
  slug: nao-labs-post-api-automations-automationid-run-response
jsonld:
- class_count: 1
  name: Nao Labs Context
  property_count: 3
  slug: nao-labs-context
layout: provider
modified: '2026-12-23'
name: nao Labs
nav: Providers
network: true
overview: 'nao Labs is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Analytics, Open Source, Agentic BI, Data Platform, and Cloud.


  The nao Labs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  nao Labs'' developer surface includes authentication, pricing, getting-started guide, documentation, and 16 more developer resources.'
plans:
- name: nao Labs Plans Pricing
  plan_count: 7
  slug: nao-labs-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: nao Labs API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: nao-labs-rules
score:
  band: thin
  composite: 31.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 31.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.9
  coverage:
    artifact_dirs: 20
    catalog_earned: 60.2
    catalog_earned_first_party: 12.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 19.7
    developer_ergonomics: 32.6
    discoverability: 64.3
    operational_transparency: 4.8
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: nao Labs Authentication
  slug: nao-labs-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: nao Labs Domain Security
  slug: nao-labs-domain-security
  summary_line: TLSv1.3 · DMARC
slug: nao-labs
tags:
- Analytics
- Open Source
- Agentic BI
- Data Platform
- Cloud
website: https://getnao.io/
---
