---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    operation_distinctiveness: distinct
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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Imprezia API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-17); not the provider's own document.
  name: Imprezia API
  slug: imprezia-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/imprezia/rules/imprezia-rules.yml
  title: ''
  type: Spectral
  url: rules/imprezia-rules.yml
- group: design
  href: https://artifacts.apis.io/imprezia/json-ld/imprezia-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/imprezia-context.jsonld
- group: design
  href: https://artifacts.apis.io/imprezia/vocabulary/imprezia-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/imprezia-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/imprezia/data-model/imprezia-data-model.yml
  title: ''
  type: DataModel
  url: data-model/imprezia-data-model.yml
- group: design
  href: https://artifacts.apis.io/imprezia/conformance/imprezia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/imprezia-conformance.yml
- group: other
  href: https://artifacts.apis.io/imprezia/hosts/imprezia-hosts.yml
  title: ''
  type: Hosts
  url: hosts/imprezia-hosts.yml
- group: other
  href: https://artifacts.apis.io/imprezia/vendors/imprezia-vendors.yml
  title: ''
  type: Vendors
  url: vendors/imprezia-vendors.yml
- group: build
  href: https://artifacts.apis.io/imprezia/packages/imprezia-packages.yml
  title: ''
  type: SDKs
  url: packages/imprezia-packages.yml
- group: build
  href: https://artifacts.apis.io/imprezia/packages/imprezia-packages.yml
  title: ''
  type: Packages
  url: packages/imprezia-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.imprezia.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.imprezia.com/privacy
- group: other
  title: ''
  type: Leadership
  url: https://www.imprezia.com/team
- group: docs
  title: ''
  type: Documentation
  url: https://demo.imprezia.ai/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.imprezia.com/developers
- group: company
  title: ''
  type: Blog
  url: https://www.imprezia.com/blog
- group: auth
  href: https://artifacts.apis.io/imprezia/security/imprezia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/imprezia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.imprezia.com
coverage:
  checked: '2026-12-17'
  detail: The SDK documentation at https://demo.imprezia.ai/docs is a JavaScript‑rendered HTML page with no machine‑readable OpenAPI, AsyncAPI, GraphQL or other contract.
  evidence:
  - status: 200
    url: https://demo.imprezia.ai/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-17'
description: Imprezia is an AI-native ad network that enables developers to monetize AI-driven conversations. By providing a lightweight SDK, Imprezia turns chatbot, virtual assistant, and copilot interactions into revenue streams. The platform offers real‑time bidding, detailed analytics, and flexible pricing models, allowing publishers to integrate ads seamlessly into any conversational AI experience. Imprezia focuses on privacy‑first data handling and supports major AI frameworks, making it easy for developers to add monetization without compromising user trust.
image: https://www.imprezia.com/og-image.png?v=2
json_schemas:
- name: GetV1PublisherReportsSitesResponse
  property_count: 1
  slug: imprezia-get-v1-publisher-reports-sites-response
- name: PostV1BidRequest
  property_count: 7
  slug: imprezia-post-v1-bid-request
jsonld:
- class_count: 2
  name: Imprezia Context
  property_count: 8
  slug: imprezia-context
layout: provider
modified: '2026-12-17'
name: Imprezia
nav: Providers
network: true
overview: 'Imprezia is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Monetization, Intent Exchange, Platform, Developers, and DSP.


  The Imprezia catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Imprezia''s developer surface includes documentation, engineering blog, and 15 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Imprezia API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: imprezia-rules
score:
  band: emerging
  composite: 23.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.16
      facet: regulatory
      mean: 15.1
      score: 16.2
      weight: 0.15
    base: 23.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.28
  coverage:
    artifact_dirs: 17
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 22.4
    developer_ergonomics: 27.9
    discoverability: 58.9
    operational_transparency: 0.0
  previous_composite: 23.3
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
    score: 16.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Imprezia Domain Security
  slug: imprezia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: imprezia
tags:
- AI Monetization
- Intent Exchange
- Platform
- Developers
- DSP
website: https://www.imprezia.com
---
