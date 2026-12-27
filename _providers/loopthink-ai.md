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
  score: 14.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Loopthink API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-06); not the provider's own document.
  name: Loopthink API
  slug: loopthink-ai-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/loopthink-ai/plans/loopthink-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/loopthink-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/loopthink-ai/rules/loopthink-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/loopthink-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/loopthink-ai/json-ld/loopthink-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/loopthink-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/loopthink-ai/vocabulary/loopthink-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/loopthink-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/loopthink-ai/data-model/loopthink-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/loopthink-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/loopthink-ai/conformance/loopthink-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/loopthink-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/loopthink-ai/hosts/loopthink-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/loopthink-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/loopthink-ai/vendors/loopthink-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/loopthink-ai-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.loopthink.ai/blog/n8n-claude-connector-setup
- group: auth
  href: https://artifacts.apis.io/loopthink-ai/security/loopthink-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loopthink-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.loopthink.ai
- group: docs
  title: ''
  type: Documentation
  url: https://www.loopthink.ai/connect
- group: commercial
  title: ''
  type: Pricing
  url: https://www.loopthink.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.loopthink.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.loopthink.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.loopthink.ai/terms-and-conditions
- group: commercial
  title: ''
  type: DataProcessingAgreement
  url: https://www.loopthink.ai/dpa
- group: other
  title: ''
  type: Subprocessors
  url: https://www.loopthink.ai/subprocessors
coverage:
  checked: '2026-12-06'
  detail: The provider's documentation pages are HTML without any published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://www.loopthink.ai/connect
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-06'
description: Loopthink provides a hosted AI gateway (Model Context Protocol) that connects large language model assistants such as Claude, ChatGPT, and Langdock to business systems via a secure, audited, EU‑hosted service. Users sign in per‑person, each call is logged, and connectors are available for Google Search Console, Google Ads, n8n, HubSpot, Salesforce, Stripe, GitHub, PostgreSQL and many more. The platform offers a free tier for two connectors and paid plans starting at €19 per month, with enterprise options and data‑processing agreements ensuring European sovereignty. Loopthink is operated by TechnologyCircle GmbH in Hamburg, Germany.
image: https://www.loopthink.ai/og-image.png
json_schemas:
- name: GetAuthenticationRegistrationidResponse
  property_count: 1
  slug: loopthink-ai-get-authentication-registrationid-response
- name: PostAuthenticationRequest
  property_count: 7
  slug: loopthink-ai-post-authentication-request
jsonld:
- class_count: 2
  name: Loopthink Ai Context
  property_count: 8
  slug: loopthink-ai-context
layout: provider
modified: '2026-12-06'
name: Loopthink
nav: Providers
network: true
overview: 'Loopthink is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Gateways, Integration, EU-hosted, and Software-as-a-Service.


  The Loopthink catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Loopthink''s developer surface includes getting-started guide, documentation, pricing, engineering blog, and 14 more developer resources.'
plans:
- name: Loopthink Plans Pricing
  plan_count: 4
  slug: loopthink-ai-plans-pricing
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Loopthink API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: loopthink-ai-rules
score:
  band: thin
  composite: 28.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.41
      facet: regulatory
      mean: 15.1
      score: 17.8
      weight: 0.15
    base: 28.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.91
  coverage:
    artifact_dirs: 20
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 21.1
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.9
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
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/loopthink-ai/loopthink-ai-2026-12-08T225316.png
security:
- kind: authentication
  name: Loopthink Authentication
  slug: loopthink-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Loopthink Domain Security
  slug: loopthink-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: loopthink-ai
tags:
- Artificial Intelligence
- Gateways
- Integration
- EU-hosted
- Software-as-a-Service
website: https://www.loopthink.ai
---
