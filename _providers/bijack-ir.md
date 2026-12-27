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
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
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
  score: 24.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Bijack Agentic Access
  operation_count: 1
  slug: bijack-ir-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: https://bijack.ir
  baseurl_source: declared
  description: The Loadboard API from Bijack — 1 operation(s) for loadboard.
  name: Bijack Loadboard API
  slug: bijack-ir-loadboard-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/bijack-ir/agentic-access/bijack-ir-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bijack-ir-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/bijack-ir/rules/bijack-ir-rules.yml
  title: ''
  type: Spectral
  url: rules/bijack-ir-rules.yml
- group: design
  href: https://artifacts.apis.io/bijack-ir/json-ld/bijack-ir-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bijack-ir-context.jsonld
- group: design
  href: https://artifacts.apis.io/bijack-ir/vocabulary/bijack-ir-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bijack-ir-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/bijack-ir/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bijack-ir/data-model/bijack-ir-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bijack-ir-data-model.yml
- group: design
  href: https://artifacts.apis.io/bijack-ir/conventions/bijack-ir-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/bijack-ir-conventions.yml
- group: design
  href: https://artifacts.apis.io/bijack-ir/conventions/bijack-ir-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bijack-ir-conventions.yml
- group: design
  href: https://artifacts.apis.io/bijack-ir/errors/bijack-ir-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bijack-ir-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bijack-ir/conformance/bijack-ir-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bijack-ir-conformance.yml
- group: other
  href: https://artifacts.apis.io/bijack-ir/hosts/bijack-ir-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bijack-ir-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://bijack.ir/loadboard/login
- group: auth
  href: https://artifacts.apis.io/bijack-ir/authentication/bijack-ir-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bijack-ir-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bijack-ir/security/bijack-ir-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bijack-ir-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bijack.ir/
created: '2026-11-02'
description: بیجک یک بستر اعلام بار آزاد و دسترسی به سالن‌های اعلام بار است. اطلاعات بارها توسط کاربران ثبت یا منتشر می‌شود و لازم است پیش از هر توافق، هویت طرف مقابل، مشخصات بار، کرایه، بیمه، مجوز حمل و بارنامه از مسیرهای قانونی بررسی شود. این پلتفرم به صاحبان بار، اعلام‌کنندگان بار، شرکت‌های حمل‌ونقل و رانندگان کمک می‌کند بارها را ساختاریافته‌تر ثبت، جست‌وجو و پیگیری کنند.
jsonld:
- class_count: 4
  name: Bijack Ir Context
  property_count: 36
  slug: bijack-ir-context
layout: provider
modified: '2026-11-02'
name: Bijack
nav: Providers
network: true
overview: 'Bijack publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Loadboard API. Tagged areas include Logistics, Freight, Transportation, Marketplace, and Iran.


  The Bijack catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Bijack''s developer surface includes authentication and 14 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Bijack API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: bijack-ir-rules
score:
  band: thin
  composite: 26.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.85
  coverage:
    artifact_dirs: 20
    catalog_earned: 43.8
    catalog_earned_first_party: 0.0
    catalog_gap: 71.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 61.3
    developer_ergonomics: 13.4
    discoverability: 53.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - iran
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.8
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
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Bijack Authentication
  slug: bijack-ir-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Bijack Domain Security
  slug: bijack-ir-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: shipper-leads
  slug: bijack-ir-shipper-leads
  url: https://artifacts.apis.io/bijack-ir/skills/bijack-ir-shipper-leads.md
slug: bijack-ir
tags:
- Logistics
- Freight
- Transportation
- Marketplace
- Iran
website: https://bijack.ir/
---
