---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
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
  score: 31.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for generating and managing dynamic QR codes, including analytics and customization.
  name: Dynamic QR Code API
  slug: dynamic-qr-code-api
- description: 'D-QR API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-09); not the provider''s own document.'
  name: D-QR API
  slug: getdynamicqr-com-api
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/getdynamicqr-com/plans/getdynamicqr-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getdynamicqr-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getdynamicqr-com/rules/getdynamicqr-com-rules.yml
  title: ''
  type: Spectral
  url: rules/getdynamicqr-com-rules.yml
- group: design
  href: https://artifacts.apis.io/getdynamicqr-com/json-ld/getdynamicqr-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getdynamicqr-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/getdynamicqr-com/vocabulary/getdynamicqr-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getdynamicqr-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/getdynamicqr-com/data-model/getdynamicqr-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getdynamicqr-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/getdynamicqr-com/changelog/getdynamicqr-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/getdynamicqr-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/getdynamicqr-com/authentication/getdynamicqr-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getdynamicqr-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/getdynamicqr-com/conformance/getdynamicqr-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getdynamicqr-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getdynamicqr-com/llms/getdynamicqr-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getdynamicqr-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/getdynamicqr-com/well-known/getdynamicqr-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getdynamicqr-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getdynamicqr-com/hosts/getdynamicqr-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getdynamicqr-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getdynamicqr.com/terms
- group: auth
  title: ''
  type: Security
  url: https://getdynamicqr.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getdynamicqr.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://getdynamicqr.com/pricing
- group: start
  title: ''
  type: Login
  url: https://getdynamicqr.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://getdynamicqr.com/user/developer
- group: operate
  title: ''
  type: ChangeLog
  url: https://getdynamicqr.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://getdynamicqr.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://getdynamicqr.com/blog/whatsapp-qr-codes-customer-support
- group: auth
  href: https://artifacts.apis.io/getdynamicqr-com/security/getdynamicqr-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/getdynamicqr-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/getdynamicqr-com/security/getdynamicqr-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getdynamicqr-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getdynamicqr.com/
coverage:
  checked: '2026-11-10'
  detail: Developer portal pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://getdynamicqr.com/user/developer
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-09'
description: D-QR provides a dynamic QR code generation platform that allows users to edit QR codes after printing, offering scan analytics, bot filtering, and an MCP server for AI assistants. The service includes customizable QR codes, real‑time analytics dashboards, and integration options for developers. Pricing starts at $5 per month, targeting businesses and developers needing flexible QR solutions.
image: https://getdynamicqr.com/storage/settings/LemFH3RUOU6bNsLeRPbpoabhvbxd43WqZz4t7wU8.png
json_schemas:
- name: PostApiV1QrcodesRequest
  property_count: 3
  slug: getdynamicqr-com-post-api-v1-qrcodes-request
jsonld:
- class_count: 1
  name: Getdynamicqr Com Context
  property_count: 3
  slug: getdynamicqr-com-context
layout: provider
modified: '2026-11-09'
name: D-QR
nav: Providers
network: true
overview: 'D-QR is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include QR Codes, Dynamic, Analytics, and Software-as-a-Service.


  The D-QR catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  D-QR''s developer surface includes changelog, authentication, pricing, engineering blog, getting-started guide, and 18 more developer resources.'
plans:
- name: D-QR Plans Pricing
  plan_count: 9
  slug: getdynamicqr-com-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: D-QR API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: getdynamicqr-com-rules
score:
  band: thin
  composite: 37.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 35.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.89
  coverage:
    artifact_dirs: 21
    catalog_earned: 55.2
    catalog_earned_first_party: 12.0
    catalog_gap: 59.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 19.7
    developer_ergonomics: 34.9
    discoverability: 55.4
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.9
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
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getdynamicqr-com/getdynamicqr-com-2026-12-08T212039.png
security:
- kind: authentication
  name: D-QR Authentication
  slug: getdynamicqr-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: D-QR Domain Security
  slug: getdynamicqr-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: D-QR Vulnerability Disclosure
  slug: getdynamicqr-com-vulnerability-disclosure
  summary_line: no policy recorded
slug: getdynamicqr-com
tags:
- QR Codes
- Dynamic
- Analytics
- Software-as-a-Service
website: https://getdynamicqr.com/
---
