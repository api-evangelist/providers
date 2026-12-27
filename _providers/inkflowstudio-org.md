---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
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
    operation_distinctiveness: distinct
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
  score: 20.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Inkflow Studio API (no public machine‑readable contract found)
  name: Inkflow API
  slug: inkflow-api
- baseURL: https://api.inkflowstudio.org
  baseurl_source: declared
  description: 'INKFLOW API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-12); not the provider''s own document.'
  name: INKFLOW API
  slug: inkflowstudio-org-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/inkflowstudio-org/capabilities/inkflowstudio-org-capability-edges.yml
  title: INKFLOW Business Capability Map
  type: CapabilityMap
  url: capabilities/inkflowstudio-org-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/inkflowstudio-org/plans/inkflowstudio-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/inkflowstudio-org-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/inkflowstudio-org/rules/inkflowstudio-org-rules.yml
  title: ''
  type: Spectral
  url: rules/inkflowstudio-org-rules.yml
- group: design
  href: https://artifacts.apis.io/inkflowstudio-org/json-ld/inkflowstudio-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/inkflowstudio-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/inkflowstudio-org/vocabulary/inkflowstudio-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/inkflowstudio-org-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/inkflowstudio-org/data-model/inkflowstudio-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/inkflowstudio-org-data-model.yml
- group: design
  href: https://artifacts.apis.io/inkflowstudio-org/conformance/inkflowstudio-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/inkflowstudio-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/inkflowstudio-org/llms/inkflowstudio-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inkflowstudio-org-llms.txt
- group: other
  href: https://artifacts.apis.io/inkflowstudio-org/a2a/inkflowstudio-org-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/inkflowstudio-org-a2a.yml
- group: other
  href: https://artifacts.apis.io/inkflowstudio-org/hosts/inkflowstudio-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inkflowstudio-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/inkflowstudio-org/vendors/inkflowstudio-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/inkflowstudio-org-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://inkflowstudio.org/terms
- group: operate
  title: ''
  type: Support
  url: https://inkflowstudio.org/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://inkflowstudio.org/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://app.inkflowstudio.org/pricing
- group: start
  title: ''
  type: Login
  url: https://app.inkflowstudio.org/login
- group: auth
  href: https://artifacts.apis.io/inkflowstudio-org/security/inkflowstudio-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inkflowstudio-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inkflowstudio.org/
coverage:
  checked: '2026-11-12'
  detail: Provider's docs are rendered via JavaScript and no machine‑readable OpenAPI spec is available.
  evidence:
  - status: 200
    url: https://inkflowstudio.org/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-12'
description: INKFLOW Studio is a UK‑based AI writing platform that generates whole books, series, manuals and SOPs from user ideas. It supports 26 languages, offers free initial chapters, and provides translation and rewriting services. The service emphasizes privacy, with user content kept private and not sold.
image: https://inkflowstudio.org/og.png
json_schemas:
- name: PostApiAgentsFreeChapterRequest
  property_count: 3
  slug: inkflowstudio-org-post-api-agents-free-chapter-request
jsonld:
- class_count: 1
  name: Inkflowstudio Org Context
  property_count: 3
  slug: inkflowstudio-org-context
layout: provider
modified: '2026-11-12'
name: INKFLOW
nav: Providers
network: true
overview: 'INKFLOW is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Writing, Books, Software-as-a-Service, and United Kingdom.


  The INKFLOW catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  INKFLOW''s developer surface includes support, pricing, and 16 more developer resources.'
plans:
- name: INKFLOW Plans Pricing
  plan_count: 8
  slug: inkflowstudio-org-plans-pricing
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: INKFLOW API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: inkflowstudio-org-rules
score:
  band: thin
  composite: 29.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 29.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.96
  coverage:
    artifact_dirs: 19
    catalog_earned: 60.2
    catalog_earned_first_party: 12.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 21.0
    developer_ergonomics: 4.7
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.0
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/inkflowstudio-org/inkflowstudio-org-2026-12-08T220558.png
security:
- kind: domain-security
  name: INKFLOW Domain Security
  slug: inkflowstudio-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: inkflowstudio-org
tags:
- Artificial Intelligence
- Writing
- Books
- Software-as-a-Service
- United Kingdom
website: https://inkflowstudio.org/
---
