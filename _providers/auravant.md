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
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.auravant.com
  baseurl_source: declared
  description: 'Auravant API as documented publicly: 64 operations. Contract generated from the documentation by API Evangelist (2026-11-09); not the provider''s own document.'
  name: Auravant API
  slug: auravant-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/auravant/rules/auravant-rules.yml
  title: ''
  type: Spectral
  url: rules/auravant-rules.yml
- group: design
  href: https://artifacts.apis.io/auravant/json-ld/auravant-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/auravant-context.jsonld
- group: design
  href: https://artifacts.apis.io/auravant/vocabulary/auravant-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/auravant-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/auravant/data-model/auravant-data-model.yml
  title: ''
  type: DataModel
  url: data-model/auravant-data-model.yml
- group: operate
  href: https://artifacts.apis.io/auravant/changelog/auravant-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/auravant-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.auravant.com/seguridad/
- group: auth
  href: https://artifacts.apis.io/auravant/security/auravant-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/auravant-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/auravant/conformance/auravant-conformance.yml
  title: ''
  type: Conformance
  url: conformance/auravant-conformance.yml
- group: other
  href: https://artifacts.apis.io/auravant/hosts/auravant-hosts.yml
  title: ''
  type: Hosts
  url: hosts/auravant-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.auravant.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://www.auravant.com/en/help/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.auravant.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.auravant.com/en/press/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.auravant.com/whats-new/
- group: company
  title: ''
  type: Blog
  url: https://www.auravant.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.auravant.com/docs/intro/getting_started/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.auravant.com/
- group: auth
  href: https://artifacts.apis.io/auravant/security/auravant-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/auravant-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/auravant/security/auravant-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/auravant-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/auravant/security/auravant-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/auravant-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.auravant.com/
coverage:
  checked: '2026-11-09'
  detail: Provider's documentation hosts return HTML pages for typical OpenAPI URLs but no machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://apis.auravant.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: Auravant is a digital agriculture platform that empowers farmers with precision farming tools, variable dosing, and crop monitoring. The solution enables sustainable and efficient yields through a user‑friendly app, integrating data analytics, field management, and real‑time insights to optimize agricultural practices across Spain and beyond.
image: https://www.auravant.com/wp-content/uploads/2021/04/Logotipo-Auravant.png
json_schemas:
- name: PatchRegistroCampoAplicacionRequest
  property_count: 10
  slug: auravant-patch-registro-campo-aplicacion-request
- name: PostRegistroCampoAplicacionRequest
  property_count: 11
  slug: auravant-post-registro-campo-aplicacion-request
- name: PostRegistroCampoCosechaRequest
  property_count: 14
  slug: auravant-post-registro-campo-cosecha-request
- name: PostRegistroCampoOtroslaboresRequest
  property_count: 16
  slug: auravant-post-registro-campo-otroslabores-request
- name: PostRegistroCampoSiembraRequest
  property_count: 19
  slug: auravant-post-registro-campo-siembra-request
- name: PostSpotsSpotRequest
  property_count: 11
  slug: auravant-post-spots-spot-request
jsonld:
- class_count: 70
  name: Auravant Context
  property_count: 116
  slug: auravant-context
layout: provider
modified: '2026-11-09'
name: Auravant
nav: Providers
network: true
overview: 'Auravant is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Agriculture, Digital Platform, Precision Agriculture, Sustainability, and Company.


  The Auravant catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Auravant''s developer surface includes changelog, support, pricing, engineering blog, getting-started guide, documentation, and 15 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Auravant API Rules
  rule_count: 42
  severity_counts:
    error: 38
    hint: 0
    info: 2
    warn: 2
  slug: auravant-rules
score:
  band: thin
  composite: 28.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.89
      facet: regulatory
      mean: 15.1
      score: 21.0
      weight: 0.15
    base: 27.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.51
  coverage:
    artifact_dirs: 17
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 18.1
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 24.4
    discoverability: 67.9
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/auravant/auravant-2026-12-08T193309.png
security:
- kind: domain-security
  name: Auravant Domain Security
  slug: auravant-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Auravant Vulnerability Disclosure
  slug: auravant-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Auravant Trust Center
  slug: auravant-trust-center
  summary_line: ISO 27001, GDPR
slug: auravant
tags:
- Agriculture
- Digital Platform
- Precision Agriculture
- Sustainability
- Company
website: https://www.auravant.com/
---
