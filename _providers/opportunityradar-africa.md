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
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Read‑only public feed of opportunities across East Africa.
  name: OpportunityRadar API
  slug: opportunityradar-api
- baseURL: https://api.opportunityradar.africa
  baseurl_source: declared
  conformant_ops: 1
  description: 'opportunityradar-africa API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-10-29); not the provider''s own document.'
  name: opportunityradar-africa API
  slug: opportunityradar-africa-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/opportunityradar-africa/mcp/opportunityradar-africa-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/opportunityradar-africa-hosted-mcp.yml
- group: design
  href: https://artifacts.apis.io/opportunityradar-africa/rules/opportunityradar-africa-rules.yml
  title: ''
  type: Spectral
  url: rules/opportunityradar-africa-rules.yml
- group: design
  href: https://artifacts.apis.io/opportunityradar-africa/json-ld/opportunityradar-africa-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/opportunityradar-africa-context.jsonld
- group: design
  href: https://artifacts.apis.io/opportunityradar-africa/vocabulary/opportunityradar-africa-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/opportunityradar-africa-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/opportunityradar-africa/data-model/opportunityradar-africa-data-model.yml
  title: ''
  type: DataModel
  url: data-model/opportunityradar-africa-data-model.yml
- group: design
  href: https://artifacts.apis.io/opportunityradar-africa/conventions/opportunityradar-africa-conventions.yml
  title: ''
  type: Conventions
  url: conventions/opportunityradar-africa-conventions.yml
- group: auth
  href: https://artifacts.apis.io/opportunityradar-africa/authentication/opportunityradar-africa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/opportunityradar-africa-authentication.yml
- group: design
  href: https://artifacts.apis.io/opportunityradar-africa/conformance/opportunityradar-africa-conformance.yml
  title: ''
  type: Conformance
  url: conformance/opportunityradar-africa-conformance.yml
- group: other
  href: https://artifacts.apis.io/opportunityradar-africa/hosts/opportunityradar-africa-hosts.yml
  title: ''
  type: Hosts
  url: hosts/opportunityradar-africa-hosts.yml
- group: company
  title: ''
  type: Blog
  url: https://opportunityradar.africa/blog/
- group: auth
  href: https://artifacts.apis.io/opportunityradar-africa/security/opportunityradar-africa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opportunityradar-africa-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://opportunityradar.africa/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://opportunityradar.africa/developers.html
- group: docs
  title: ''
  type: Documentation
  url: https://opportunityradar.africa/developers.html
- group: docs
  title: ''
  type: APIReference
  url: https://opportunityradar.africa/developers.html
- group: start
  title: ''
  type: GettingStarted
  url: https://opportunityradar.africa/developers.html
- group: operate
  title: ''
  type: Support
  url: https://opportunityradar.africa/contact.html
- group: commercial
  title: ''
  type: Pricing
  url: https://opportunityradar.africa/pricing.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://opportunityradar.africa/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://opportunityradar.africa/privacy.html
- group: commercial
  href: https://artifacts.apis.io/opportunityradar-africa/terms/opportunityradar-africa-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/opportunityradar-africa-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/opportunityradar-africa/privacy/opportunityradar-africa-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/opportunityradar-africa-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/opportunityradar-africa/ai-preferences/opportunityradar-africa-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/opportunityradar-africa-ai-preferences.yml
coverage:
  checked: '2026-10-29'
  detail: No OpenAPI or other machine‑readable contract found at standard locations despite public API documentation.
  evidence:
  - status: 404
    url: https://api.opportunityradar.africa/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: OpportunityRadar is an East African platform that aggregates and makes accessible jobs, tenders, grants, scholarships and other opportunities across Uganda, Kenya, Tanzania, Rwanda and Ethiopia. It provides a free daily Telegram alert service, keyword search, and a cover‑letter helper, aiming to democratize access to opportunities for users with limited internet connectivity.
json_schemas:
- name: GetApiOpportunitiesResponse
  property_count: 7
  slug: opportunityradar-africa-get-api-opportunities-response
jsonld:
- class_count: 1
  name: Opportunityradar Africa Context
  property_count: 6
  slug: opportunityradar-africa-context
layout: provider
modified: '2026-10-29'
name: opportunityradar-africa
nav: Providers
network: true
overview: 'opportunityradar-africa is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Opportunity, Africa, Job, and Tenders.


  The opportunityradar-africa catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  opportunityradar-africa''s developer surface includes authentication, engineering blog, documentation, API reference, getting-started guide, support, pricing, and 16 more developer resources.'
plans:
- name: opportunityradar-africa Plans Pricing
  plan_count: 0
  slug: opportunityradar-africa-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: opportunityradar-africa Rate Limits
  slug: opportunityradar-africa-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: opportunityradar-africa API Rules
  rule_count: 14
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 1
  slug: opportunityradar-africa-rules
score:
  band: thin
  composite: 33.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    base: 32.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.22
  coverage:
    artifact_dirs: 28
    catalog_earned: 51.2
    catalog_earned_first_party: 0.0
    catalog_gap: 63.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 21.2
    developer_ergonomics: 55.8
    discoverability: 65.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/opportunityradar-africa/opportunityradar-africa-2026-11-03T140708.png
security:
- kind: authentication
  name: opportunityradar-africa Authentication
  slug: opportunityradar-africa-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: opportunityradar-africa Domain Security
  slug: opportunityradar-africa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: opportunityradar-africa
tags:
- Company
- Opportunity
- Africa
- Job
- Tenders
- Grants
- Technology
website: https://opportunityradar.africa/
---
