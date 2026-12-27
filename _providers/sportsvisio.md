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
    pagination_ratio: false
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
  score: 16.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for SportsVisio platform providing basketball statistics and highlights. Documentation is available at the Help Center but no machine‑readable contract was found.
  name: SportsVisio API
  slug: sportsvisio-api-2
- baseURL: https://api.sportsvisio-api.com
  baseurl_source: declared
  description: SportsVisio API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-22); not the provider's own document.
  name: SportsVisio API
  slug: sportsvisio-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/sportsvisio/plans/sportsvisio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sportsvisio-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sportsvisio/rules/sportsvisio-rules.yml
  title: ''
  type: Spectral
  url: rules/sportsvisio-rules.yml
- group: design
  href: https://artifacts.apis.io/sportsvisio/json-ld/sportsvisio-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sportsvisio-context.jsonld
- group: design
  href: https://artifacts.apis.io/sportsvisio/vocabulary/sportsvisio-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sportsvisio-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sportsvisio/data-model/sportsvisio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sportsvisio-data-model.yml
- group: design
  href: https://artifacts.apis.io/sportsvisio/conformance/sportsvisio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sportsvisio-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sportsvisio/llms/sportsvisio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sportsvisio-llms.txt
- group: auth
  href: https://artifacts.apis.io/sportsvisio/well-known/sportsvisio-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sportsvisio-help-security.txt
- group: agent
  href: https://artifacts.apis.io/sportsvisio/well-known/sportsvisio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sportsvisio-well-known.yml
- group: other
  href: https://artifacts.apis.io/sportsvisio/hosts/sportsvisio-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sportsvisio-hosts.yml
- group: other
  href: https://artifacts.apis.io/sportsvisio/vendors/sportsvisio-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sportsvisio-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.sportsvisio.com/en/
- group: company
  title: ''
  type: Newsroom
  url: https://www.sportsvisio.com/press
- group: start
  title: ''
  type: GettingStarted
  url: https://help.sportsvisio.com/en/articles/16498991-getting-started-first-run-setup
- group: docs
  title: ''
  type: Documentation
  url: https://help.sportsvisio.com/
- group: auth
  href: https://artifacts.apis.io/sportsvisio/security/sportsvisio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sportsvisio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sportsvisio.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sportsvisio.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sportsvisio.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sportsvisio.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.sportsvisio.com/blog
- group: operate
  title: ''
  type: Contact
  url: https://www.sportsvisio.com/contact
coverage:
  checked: '2026-12-22'
  detail: Help Center pages are readable but no OpenAPI/GraphQL/AsyncAPI spec was discovered.
  evidence:
  - status: 404
    url: https://api.sportsvisio.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-22'
description: SportsVisio provides an AI-powered basketball statistics and highlights platform. Coaches, leagues, and players can upload game footage and receive automated box scores, player metrics, and highlight reels within hours. The service aims to replace manual stat crews with computer vision and machine learning, offering multi‑sport support, real‑time insights, and integration tools for teams and broadcasters.
image: https://cdn.prod.website-files.com/65e8aed006e727499442ecb0/6603061a939723ecfae35165_hero_img%20group_desktop_company.webp
json_schemas:
- name: GetDevicesListResponse
  property_count: 2
  slug: sportsvisio-get-devices-list-response
- name: GetProgramsListResponse
  property_count: 2
  slug: sportsvisio-get-programs-list-response
- name: GetScheduledGamesListAllResponse
  property_count: 7
  slug: sportsvisio-get-scheduled-games-list-all-response
- name: PostUploadRequest
  property_count: 2
  slug: sportsvisio-post-upload-request
- name: PostUploadResponse
  property_count: 4
  slug: sportsvisio-post-upload-response
- name: PostUploadValidateUrlResponse
  property_count: 4
  slug: sportsvisio-post-upload-validate-url-response
jsonld:
- class_count: 7
  name: Sportsvisio Context
  property_count: 18
  slug: sportsvisio-context
layout: provider
modified: '2026-12-22'
name: SportsVisio
nav: Providers
network: true
overview: 'SportsVisio is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Basketball, Volleyball, AI Analytics, Sports Stats, and Video Highlights.


  The SportsVisio catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SportsVisio''s developer surface includes support, getting-started guide, documentation, pricing, engineering blog, and 17 more developer resources.'
plans:
- name: SportsVisio Plans Pricing
  plan_count: 4
  slug: sportsvisio-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: SportsVisio API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: sportsvisio-rules
score:
  band: thin
  composite: 35.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 34.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.08
  coverage:
    artifact_dirs: 16
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 28.1
    developer_ergonomics: 27.9
    discoverability: 76.8
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SportsVisio Domain Security
  slug: sportsvisio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sportsvisio
tags:
- Basketball
- Volleyball
- AI Analytics
- Sports Stats
- Video Highlights
website: https://www.sportsvisio.com/
---
