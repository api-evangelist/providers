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
    event_surface_described: verified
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Kolvera platform, providing endpoints for outreach, enrichment, CRM integration and scheduling.
  name: Kolvera API
  slug: api
- description: 'Kolvera API as documented publicly: 99 operations. Contract generated from the documentation by API Evangelist (2026-11-14); not the provider''s own document.'
  name: Kolvera API
  slug: kolvera-io-api
artifact_total: 10
asyncapis:
- description: ''
  name: Kolvera Io Webhooks
  slug: kolvera-io-webhooks
common:
- group: other
  href: https://artifacts.apis.io/kolvera-io/capabilities/kolvera-io-capability-edges.yml
  title: Kolvera Business Capability Map
  type: CapabilityMap
  url: capabilities/kolvera-io-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/kolvera-io/plans/kolvera-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kolvera-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kolvera-io/rules/kolvera-io-rules.yml
  title: ''
  type: Spectral
  url: rules/kolvera-io-rules.yml
- group: design
  href: https://artifacts.apis.io/kolvera-io/json-ld/kolvera-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kolvera-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/kolvera-io/vocabulary/kolvera-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kolvera-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kolvera-io/asyncapi/kolvera-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/kolvera-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/kolvera-io/data-model/kolvera-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kolvera-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/kolvera-io/changelog/kolvera-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kolvera-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/kolvera-io/conformance/kolvera-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kolvera-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kolvera-io/llms/kolvera-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kolvera-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/kolvera-io/well-known/kolvera-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kolvera-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/kolvera-io/hosts/kolvera-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kolvera-io-hosts.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.kolvera.io/integrations/webhooks
- group: operate
  title: ''
  type: Support
  url: https://www.kolvera.io/help
- group: auth
  title: ''
  type: Security
  url: https://www.kolvera.io/security/
- group: other
  title: ''
  type: Leadership
  url: https://www.kolvera.io/guide/features/team
- group: start
  title: ''
  type: GettingStarted
  url: https://www.kolvera.io/guide/quick-start
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.kolvera.io/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.kolvera.io/changelog
- group: start
  title: ''
  type: SignUp
  url: https://www.kolvera.io/auth/register
- group: auth
  href: https://artifacts.apis.io/kolvera-io/security/kolvera-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kolvera-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kolvera-io/security/kolvera-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kolvera-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kolvera.io/
- group: company
  title: ''
  type: Blog
  url: https://www.kolvera.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.kolvera.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kolvera.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kolvera.io/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://www.kolvera.io/
coverage:
  checked: '2026-11-14'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite developer portal documentation.
  evidence:
  - status: 0
    url: https://api.kolvera.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-13'
description: Kolvera is an AI‑powered business development platform built for Australian recruitment agencies. It consolidates outreach, enrichment, CRM integration and scheduling into a single workflow, offering AU‑first data sources like SEEK and local compliance. Founded by Daniel Bryant, Kolvera aims to replace multiple costly SaaS tools with a unified solution priced from A$79 per month, providing 50 free trial credits and a focus on Australian market needs.
image: https://www.kolvera.io/static/img/kolvera-og-share.png
json_schemas:
- name: PatchApiV2WebhooksSubscriptionidRequest
  property_count: 1
  slug: kolvera-io-patch-api-v2-webhooks-subscriptionid-request
- name: PostApiV2WebhooksRequest
  property_count: 3
  slug: kolvera-io-post-api-v2-webhooks-request
jsonld:
- class_count: 2
  name: Kolvera Io Context
  property_count: 4
  slug: kolvera-io-context
layout: provider
modified: '2026-11-13'
name: Kolvera
nav: Providers
network: true
overview: 'Kolvera is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Recruiting, Artificial Intelligence, Business Development, and Australia.


  The Kolvera catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Kolvera''s developer surface includes changelog, support, getting-started guide, signup flow, engineering blog, pricing, documentation, and 21 more developer resources.'
plans:
- name: Kolvera Plans Pricing
  plan_count: 2
  slug: kolvera-io-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Kolvera API Rules
  rule_count: 42
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 5
  slug: kolvera-io-rules
score:
  band: developing
  composite: 41.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 39.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.32
  coverage:
    artifact_dirs: 23
    catalog_earned: 59.8
    catalog_earned_first_party: 8.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 31.0
    developer_ergonomics: 37.2
    discoverability: 66.1
    operational_transparency: 31.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.3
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
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kolvera-io/kolvera-io-2026-12-08T223252.png
security:
- kind: domain-security
  name: Kolvera Domain Security
  slug: kolvera-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Kolvera Vulnerability Disclosure
  slug: kolvera-io-vulnerability-disclosure
  summary_line: no policy recorded
slug: kolvera-io
tags:
- Company
- Recruiting
- Artificial Intelligence
- Business Development
- Australia
website: https://kolvera.io/
---
