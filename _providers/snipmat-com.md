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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: snipmat Agentic Access
  operation_count: 2
  slug: snipmat-com-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- baseURL: https://snipmat.com
  baseurl_source: declared
  description: The Account API from snipmat — 1 operation(s) for account.
  name: snipmat Account API
  slug: snipmat-com-account-api
- baseURL: https://snipmat.com
  baseurl_source: declared
  description: The Removebg API from snipmat — 1 operation(s) for removebg.
  name: snipmat Removebg API
  slug: snipmat-com-removebg-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/snipmat-com/capabilities/snipmat-com-capability-edges.yml
  title: snipmat Business Capability Map
  type: CapabilityMap
  url: capabilities/snipmat-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/snipmat-com/agentic-access/snipmat-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/snipmat-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/snipmat-com/plans/snipmat-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/snipmat-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/snipmat-com/rules/snipmat-com-rules.yml
  title: ''
  type: Spectral
  url: rules/snipmat-com-rules.yml
- group: design
  href: https://artifacts.apis.io/snipmat-com/json-ld/snipmat-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/snipmat-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/snipmat-com/vocabulary/snipmat-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/snipmat-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/snipmat-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/snipmat-com/data-model/snipmat-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/snipmat-com-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://snipmat.com/terms
- group: design
  href: https://artifacts.apis.io/snipmat-com/errors/snipmat-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/snipmat-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/snipmat-com/conformance/snipmat-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/snipmat-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/snipmat-com/llms/snipmat-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/snipmat-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/snipmat-com/well-known/snipmat-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/snipmat-com-security.txt
- group: agent
  href: https://artifacts.apis.io/snipmat-com/well-known/snipmat-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/snipmat-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/snipmat-com/hosts/snipmat-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/snipmat-com-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://snipmat.com/login
- group: auth
  href: https://artifacts.apis.io/snipmat-com/authentication/snipmat-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/snipmat-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/snipmat-com/security/snipmat-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/snipmat-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/snipmat-com/security/snipmat-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/snipmat-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://snipmat.com/
- group: docs
  title: ''
  type: Documentation
  url: https://snipmat.com/api
- group: docs
  title: ''
  type: APIReference
  url: https://snipmat.com/api/v1.0/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://snipmat.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://snipmat.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://snipmat.com/privacy
created: '2026-11-24'
description: snipmat provides AI-powered background removal for images, offering free full‑resolution downloads via its web editor and a developer API. Users can batch process up to 100 images, with free tier limits of 20 images per day on the web and 50 API credits per month. Paid plans start at $9/month for higher credit packs. Images are auto‑deleted after a set period, and the service does not use uploaded images to train models.
image: https://snipmat.com/og.png
json_schemas:
- name: AccountResponse
  property_count: 1
  slug: snipmat-com-account-response
- name: RemoveBgRequest
  property_count: 13
  slug: snipmat-com-remove-bg-request
jsonld:
- class_count: 3
  name: Snipmat Com Context
  property_count: 15
  slug: snipmat-com-context
layout: provider
modified: '2026-11-24'
name: snipmat
nav: Providers
network: true
overview: 'snipmat publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Account API and Removebg API. Tagged areas include Company, Artificial Intelligence, Background Removal, and Image Processing.


  The snipmat catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  snipmat''s developer surface includes authentication, documentation, API reference, pricing, and 21 more developer resources.'
plans:
- name: snipmat Plans Pricing
  plan_count: 6
  slug: snipmat-com-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: snipmat API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: snipmat-com-rules
score:
  band: developing
  composite: 47.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.91
      facet: regulatory
      mean: 15.1
      score: 27.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.4
  coverage:
    artifact_dirs: 23
    catalog_earned: 63.2
    catalog_earned_first_party: 12.0
    catalog_gap: 51.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 62.6
    developer_ergonomics: 34.2
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: snipmat Authentication
  slug: snipmat-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: snipmat Domain Security
  slug: snipmat-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: snipmat Vulnerability Disclosure
  slug: snipmat-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: snipmat-com
tags:
- Company
- Artificial Intelligence
- Background Removal
- Image Processing
website: https://snipmat.com/
---
