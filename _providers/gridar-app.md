---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public REST API documented at https://gridar.app/docs/api
  name: Gridar API
  slug: gridar-api
- baseURL: https://api.gridar.app
  baseurl_source: declared
  description: 'Gridar API as documented publicly: 27 operations. Contract generated from the documentation by API Evangelist (2026-11-10); not the provider''s own document.'
  name: Gridar API
  slug: gridar-app-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/gridar-app/capabilities/gridar-app-capability-edges.yml
  title: Gridar Business Capability Map
  type: CapabilityMap
  url: capabilities/gridar-app-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/gridar-app/rate-limits/gridar-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gridar-app-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gridar-app/plans/gridar-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gridar-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gridar-app/rules/gridar-app-rules.yml
  title: ''
  type: Spectral
  url: rules/gridar-app-rules.yml
- group: design
  href: https://artifacts.apis.io/gridar-app/json-ld/gridar-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gridar-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/gridar-app/vocabulary/gridar-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gridar-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gridar-app/data-model/gridar-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gridar-app-data-model.yml
- group: operate
  href: https://artifacts.apis.io/gridar-app/changelog/gridar-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gridar-app-changelog.yml
- group: design
  href: https://artifacts.apis.io/gridar-app/conformance/gridar-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gridar-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gridar-app/llms/gridar-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gridar-app-llms.txt
- group: other
  href: https://artifacts.apis.io/gridar-app/hosts/gridar-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gridar-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/gridar-app/vendors/gridar-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gridar-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gridar.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gridar.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://gridar.app/docs/plans-credits
- group: start
  title: ''
  type: Login
  url: https://gridar.app/login
- group: docs
  title: ''
  type: Documentation
  url: https://gridar.app/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://gridar.app/docs/changelog
- group: company
  title: ''
  type: Blog
  url: https://gridar.app/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://gridar.app/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/gridar-app/security/gridar-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gridar-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gridar.app/
coverage:
  checked: '2026-11-10'
  detail: Docs page https://gridar.app/docs/api returns HTML but no OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://gridar.app/docs/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: Gridar is a SaaS platform operated by Arivex Studio, based in Québec, Canada. It automates SEO content creation, audits, and publishing for small and medium businesses. Users can generate AI‑written articles, perform SEO audits, track Google rankings, and integrate with existing WordPress sites, all through a unified dashboard. The service offers various tools like keyword difficulty analysis, competitor gap checks, and ROI calculators, aiming to improve online visibility for French‑Canadian SMEs.
json_schemas:
- name: PostApiBacklinksUrlResponse
  property_count: 6
  slug: gridar-app-post-api-backlinks-url-response
- name: PostApiPageSpeedUrlResponse
  property_count: 3
  slug: gridar-app-post-api-page-speed-url-response
- name: PostApiPlagiarismCheckContentResponse
  property_count: 3
  slug: gridar-app-post-api-plagiarism-check-content-response
- name: PostApiReadabilityContentLanguageResponse
  property_count: 3
  slug: gridar-app-post-api-readability-content-language-response
- name: PostApiSeoAuditAuditResponse
  property_count: 2
  slug: gridar-app-post-api-seo-audit-audit-response
- name: PostApiV1BriefCannibalisationResponse
  property_count: 5
  slug: gridar-app-post-api-v1-brief-cannibalisation-response
jsonld:
- class_count: 20
  name: Gridar App Context
  property_count: 37
  slug: gridar-app-context
layout: provider
modified: '2026-11-10'
name: Gridar
nav: Providers
network: true
overview: 'Gridar is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include SEO, Software-as-a-Service, Automation, French-Canadian, and Small Business.


  The Gridar catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Gridar''s developer surface includes changelog, pricing, documentation, engineering blog, getting-started guide, and 17 more developer resources.'
plans:
- name: Gridar Plans Pricing
  plan_count: 5
  slug: gridar-app-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 2
  name: Gridar Rate Limits
  slug: gridar-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Gridar API Rules
  rule_count: 42
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 4
  slug: gridar-app-rules
score:
  band: thin
  composite: 37.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 37.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.96
  coverage:
    artifact_dirs: 21
    catalog_earned: 75.8
    catalog_earned_first_party: 20.0
    catalog_gap: 39.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 23.3
    discoverability: 60.7
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gridar-app/gridar-app-2026-12-08T213313.png
security:
- kind: domain-security
  name: Gridar Domain Security
  slug: gridar-app-domain-security
  summary_line: TLSv1.3 · HSTS
slug: gridar-app
tags:
- SEO
- Software-as-a-Service
- Automation
- French-Canadian
- Small Business
website: https://gridar.app/
---
