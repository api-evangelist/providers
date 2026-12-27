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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: NiM Coffee Agentic Access
  operation_count: 17
  slug: nimcoffee-com-agentic-access
  summary_line: 17 operations · 7 acting
api_count: 1
apis:
- baseURL: https://mcp.nimcoffee.com
  baseurl_source: declared
  description: The 产品 API from NiM Coffee — 17 operation(s) for 产品.
  name: NiM Coffee 产品 API
  slug: nimcoffee-com-default-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/nimcoffee-com/capabilities/nimcoffee-com-capability-edges.yml
  title: NiM Coffee Business Capability Map
  type: CapabilityMap
  url: capabilities/nimcoffee-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nimcoffee-com/agentic-access/nimcoffee-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nimcoffee-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/nimcoffee-com/rules/nimcoffee-com-rules.yml
  title: ''
  type: Spectral
  url: rules/nimcoffee-com-rules.yml
- group: design
  href: https://artifacts.apis.io/nimcoffee-com/json-ld/nimcoffee-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nimcoffee-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/nimcoffee-com/vocabulary/nimcoffee-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nimcoffee-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nimcoffee-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nimcoffee-com/data-model/nimcoffee-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nimcoffee-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/nimcoffee-com/errors/nimcoffee-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nimcoffee-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nimcoffee-com/conformance/nimcoffee-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nimcoffee-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nimcoffee-com/llms/nimcoffee-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nimcoffee-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/nimcoffee-com/well-known/nimcoffee-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nimcoffee-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/nimcoffee-com/hosts/nimcoffee-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nimcoffee-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nimcoffee.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nimcoffee.com/privacy
- group: auth
  href: https://artifacts.apis.io/nimcoffee-com/authentication/nimcoffee-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nimcoffee-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nimcoffee-com/security/nimcoffee-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nimcoffee-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nimcoffee.com/
- group: docs
  title: ''
  type: Documentation
  url: https://nimcoffee.com/open
- group: docs
  title: ''
  type: APIReference
  url: https://mcp.nimcoffee.com/openapi.json
- group: agent
  title: ''
  type: LLMs
  url: https://nimcoffee.com/llms.txt
created: '2026-11-19'
description: NiM Coffee (新印象咖啡) is a Chinese coffee brand offering direct‑fire roasted specialty beans, subscription services, and an open AI‑powered platform for ordering and product recommendation. The site showcases product origins, brewing guides, and a developer‑focused Open Platform for integrating AI assistants with e‑commerce functions.
image: https://nimcoffee.com/brand/og-cover.png
json_schemas:
- name: AuthRequest
  property_count: 1
  slug: nimcoffee-com-auth-request
- name: OrderRequest
  property_count: 2
  slug: nimcoffee-com-order-request
- name: PaymentRequest
  property_count: 1
  slug: nimcoffee-com-payment-request
- name: VerifyRequest
  property_count: 2
  slug: nimcoffee-com-verify-request
jsonld:
- class_count: 6
  name: Nimcoffee Com Context
  property_count: 11
  slug: nimcoffee-com-context
layout: provider
modified: '2026-11-19'
name: NiM Coffee
nav: Providers
network: true
overview: 'NiM Coffee publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: 产品 API. Tagged areas include Coffee and AI Platform.


  The NiM Coffee catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  NiM Coffee''s developer surface includes authentication, documentation, API reference, and 17 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: NiM Coffee API Rules
  rule_count: 55
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 4
  slug: nimcoffee-com-rules
score:
  band: thin
  composite: 36.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.2
  coverage:
    artifact_dirs: 21
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 72.5
    developer_ergonomics: 29.7
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: NiM Coffee Authentication
  slug: nimcoffee-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: NiM Coffee Domain Security
  slug: nimcoffee-com-domain-security
  summary_line: TLSv1.3
skill_count: 3
skills:
- name: nimcoffee-com-auth-send-verify
  slug: nimcoffee-com-auth-send-verify
  url: https://artifacts.apis.io/nimcoffee-com/skills/nimcoffee-com-auth-send-verify.md
- name: nimcoffee-com-create-and-check-order
  slug: nimcoffee-com-create-and-check-order
  url: https://artifacts.apis.io/nimcoffee-com/skills/nimcoffee-com-create-and-check-order.md
- name: nimcoffee-com-pay-order-via-qr
  slug: nimcoffee-com-pay-order-via-qr
  url: https://artifacts.apis.io/nimcoffee-com/skills/nimcoffee-com-pay-order-via-qr.md
slug: nimcoffee-com
tags:
- Coffee
- AI Platform
website: https://nimcoffee.com/
---
