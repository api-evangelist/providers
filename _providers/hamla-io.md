---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    idempotency: derived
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Hamla provides a marketing automation API documented at the developer portal.
  name: Hamla API
  slug: hamla-api
- baseURL: https://app.hamla.io
  baseurl_source: declared
  description: 'Hamla API as documented publicly: 5 operations. Contract generated from the documentation by API Evangelist (2026-11-11); not the provider''s own document.'
  name: Hamla API
  slug: hamla-io-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/hamla-io/plans/hamla-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hamla-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hamla-io/rules/hamla-io-rules.yml
  title: ''
  type: Spectral
  url: rules/hamla-io-rules.yml
- group: design
  href: https://artifacts.apis.io/hamla-io/json-ld/hamla-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hamla-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/hamla-io/vocabulary/hamla-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hamla-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hamla-io/data-model/hamla-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hamla-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/hamla-io/conventions/hamla-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/hamla-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/hamla-io/conventions/hamla-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hamla-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/hamla-io/conformance/hamla-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hamla-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hamla-io/llms/hamla-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hamla-io-llms.txt
- group: other
  href: https://artifacts.apis.io/hamla-io/a2a/hamla-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/hamla-io-a2a.yml
- group: agent
  href: https://artifacts.apis.io/hamla-io/well-known/hamla-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hamla-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/hamla-io/hosts/hamla-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hamla-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/hamla-io/vendors/hamla-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hamla-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/hamla-io/packages/hamla-io-packages.yml
  title: ''
  type: SDKs
  url: packages/hamla-io-packages.yml
- group: build
  href: https://artifacts.apis.io/hamla-io/packages/hamla-io-packages.yml
  title: ''
  type: Packages
  url: packages/hamla-io-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hamla.io/en/terms
- group: operate
  title: ''
  type: Support
  url: https://www.hamla.io/en/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hamla.io/en/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hamla.io/en/pricing
- group: start
  title: ''
  type: Login
  url: https://app.hamla.io/auth/signin
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.hamla.io/en/developers
- group: company
  title: ''
  type: Blog
  url: https://www.hamla.io/en/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.hamla.io/reference/events
- group: start
  title: ''
  type: GettingStarted
  url: https://www.hamla.io/en/blog/how-to-market-a-lovable-app
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hamla.io/
- group: auth
  href: https://artifacts.apis.io/hamla-io/security/hamla-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hamla-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hamla.io/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.hamla.io/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.hamla.io/.well-known/skills/index.json
coverage:
  checked: '2026-11-11'
  detail: Documentation pages are markdown but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://docs.hamla.io/reference/events
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: Hamla is an AI‑powered marketing automation platform that helps businesses across retail, services, and real‑estate engage customers via WhatsApp, email, SMS, push notifications and social ads. It offers ready‑made integrations with Shopify, WooCommerce, Calendly, Meta Ads and more, plus a custom webhook API for bespoke workflows. Hamla provides a 7‑day free trial and pricing plans for growing teams.
image: https://www.hamla.io/brand/social/og/hamla-og-savanna.png
json_schemas:
- name: PostApiInstallResponse
  property_count: 3
  slug: hamla-io-post-api-install-response
- name: PostApiSdkIdentifyRequest
  property_count: 3
  slug: hamla-io-post-api-sdk-identify-request
- name: PostApiSdkTrackBatchRequest
  property_count: 1
  slug: hamla-io-post-api-sdk-track-batch-request
- name: PostApiSdkTrackBatchResponse
  property_count: 3
  slug: hamla-io-post-api-sdk-track-batch-response
- name: PostApiSdkTrackRequest
  property_count: 9
  slug: hamla-io-post-api-sdk-track-request
- name: PostApiSdkTrackResponse
  property_count: 3
  slug: hamla-io-post-api-sdk-track-response
jsonld:
- class_count: 7
  name: Hamla Io Context
  property_count: 18
  slug: hamla-io-context
layout: provider
modified: '2026-11-10'
name: Hamla
nav: Providers
network: true
overview: 'Hamla is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Marketing, Artificial Intelligence, Automation, E-Commerce, and Software-as-a-Service.


  The Hamla catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Hamla''s developer surface includes support, pricing, engineering blog, API reference, getting-started guide, documentation, and 23 more developer resources.'
plans:
- name: Hamla Plans Pricing
  plan_count: 3
  slug: hamla-io-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Hamla API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: hamla-io-rules
score:
  band: developing
  composite: 42.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 41.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.09
  coverage:
    artifact_dirs: 22
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 57.4
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 42.1
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hamla-io/hamla-io-2026-12-08T213809.png
security:
- kind: domain-security
  name: Hamla Domain Security
  slug: hamla-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hamla-io
tags:
- Marketing
- Artificial Intelligence
- Automation
- E-Commerce
- Software-as-a-Service
- Customer Engagement
website: https://hamla.io/
---
