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
- description: API for Enmacc's OTC energy trading platform, documented at the developer portal.
  name: Enmacc API
  slug: enmacc-api-2
- description: Enmacc API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-01); not the provider's own document.
  name: Enmacc API
  slug: enmacc-api
artifact_total: 10
common:
- group: auth
  href: https://artifacts.apis.io/enmacc/authentication/enmacc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/enmacc-authentication.yml
- group: other
  href: https://artifacts.apis.io/enmacc/vendors/enmacc-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/enmacc-vendors.yml
- group: design
  href: https://artifacts.apis.io/enmacc/rules/enmacc-rules.yml
  title: ''
  type: Spectral
  url: rules/enmacc-rules.yml
- group: design
  href: https://artifacts.apis.io/enmacc/json-ld/enmacc-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/enmacc-context.jsonld
- group: design
  href: https://artifacts.apis.io/enmacc/vocabulary/enmacc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/enmacc-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/enmacc/data-model/enmacc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/enmacc-data-model.yml
- group: operate
  href: https://artifacts.apis.io/enmacc/changelog/enmacc-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/enmacc-changelog.yml
- group: auth
  href: https://artifacts.apis.io/enmacc/security/enmacc-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/enmacc-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/enmacc/conformance/enmacc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/enmacc-conformance.yml
- group: auth
  href: https://artifacts.apis.io/enmacc/well-known/enmacc-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/enmacc-security.txt
- group: agent
  href: https://artifacts.apis.io/enmacc/well-known/enmacc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/enmacc-well-known.yml
- group: other
  href: https://artifacts.apis.io/enmacc/hosts/enmacc-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/enmacc-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://enmacc.com//company/trust/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://enmacc.com/legal-notice/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.enmacc.com/
- group: start
  title: ''
  type: SignUp
  url: https://enmacc.com/webinars/sign-up-for-our-live-webinar-with-jakob-bloch/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://enmacc.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://developer.enmacc.com/docs/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://enmacc.com/news/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.enmacc.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.enmacc.com/docs/release-notes
- group: company
  title: ''
  type: Blog
  url: https://enmacc.com/blog/the-state-of-ppas/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.enmacc.com/
- group: auth
  href: https://artifacts.apis.io/enmacc/security/enmacc-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/enmacc-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/enmacc/security/enmacc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enmacc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://enmacc.com
coverage:
  checked: '2026-12-01'
  detail: Developer portal provides documentation but no public OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL files are discoverable.
  evidence:
  - status: 404
    url: https://developer.enmacc.com/docs/api-overview
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Enmacc provides an over‑the‑counter (OTC) energy trading platform that enables market participants to trade electricity and gas contracts directly, offering real‑time pricing, risk management tools, and integration with existing trading systems. The platform focuses on transparency, regulatory compliance, and efficient settlement, targeting utilities, brokers, and large energy consumers seeking flexible, digital trading solutions.
json_schemas:
- name: PostAuthenticateResponse
  property_count: 1
  slug: enmacc-post-authenticate-response
jsonld:
- class_count: 1
  name: Enmacc Context
  property_count: 1
  slug: enmacc-context
layout: provider
modified: '2026-12-01'
name: Enmacc
nav: Providers
network: true
overview: 'Enmacc is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Trading, OTC, Platform, and Energy Trading.


  The Enmacc catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Enmacc''s developer surface includes authentication, changelog, signup flow, pricing, engineering blog, documentation, and 20 more developer resources.'
plans:
- name: Enmacc Plans Pricing
  plan_count: 0
  slug: enmacc-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Enmacc API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: enmacc-rules
scopes:
- name: Enmacc Scopes
  scope_count: 0
  slug: enmacc-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: thin
  composite: 36.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.84
      facet: regulatory
      mean: 13.2
      score: 38.8
      weight: 0.15
    base: 33.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.89
  coverage:
    artifact_dirs: 23
    catalog_earned: 46.2
    catalog_earned_first_party: 0.0
    catalog_gap: 68.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.6
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 19.0
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 38.1
  previous_composite: 32.3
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
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 38.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Enmacc Authentication
  slug: enmacc-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Enmacc Domain Security
  slug: enmacc-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Enmacc Vulnerability Disclosure
  slug: enmacc-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: enmacc
tags:
- Energy
- Trading
- OTC
- Platform
- Energy Trading
website: https://enmacc.com
---
