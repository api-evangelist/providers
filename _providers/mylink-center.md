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
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.2
  scored_at: '2026-12-26'
api_count: 1
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/mylink-center/plans/mylink-center-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mylink-center-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mylink-center/rules/mylink-center-rules.yml
  title: ''
  type: Spectral
  url: rules/mylink-center-rules.yml
- group: design
  href: https://artifacts.apis.io/mylink-center/json-ld/mylink-center-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mylink-center-context.jsonld
- group: design
  href: https://artifacts.apis.io/mylink-center/vocabulary/mylink-center-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mylink-center-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mylink-center/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mylink-center/data-model/mylink-center-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mylink-center-data-model.yml
- group: design
  href: https://artifacts.apis.io/mylink-center/errors/mylink-center-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mylink-center-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mylink-center/conformance/mylink-center-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mylink-center-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mylink-center/llms/mylink-center-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mylink-center-llms.txt
- group: agent
  href: https://artifacts.apis.io/mylink-center/well-known/mylink-center-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mylink-center-well-known.yml
- group: other
  href: https://artifacts.apis.io/mylink-center/hosts/mylink-center-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mylink-center-hosts.yml
- group: other
  href: https://artifacts.apis.io/mylink-center/vendors/mylink-center-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mylink-center-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mylink.center/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://mylink.center/pricing
- group: start
  title: ''
  type: Login
  url: https://mylink.center/login
- group: docs
  title: ''
  type: APIReference
  url: https://mylink.center/developers
- group: auth
  href: https://artifacts.apis.io/mylink-center/security/mylink-center-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mylink-center-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mylink.center/
created: '2026-11-18'
description: Link Center provides a dynamic QR code and short link service on a pay‑as‑you‑go model. Users can create short links and QR codes that remain editable forever, allowing destination URLs to be changed without re‑printing. The platform offers analytics on scans, routing by device, country, language or schedule, and a REST API plus MCP server for programmatic access. Credits are purchased in packs, with reads free and no subscription fees.
image: https://mylink.center/images/og.jpg
jsonld:
- class_count: 5
  name: Mylink Center Context
  property_count: 36
  slug: mylink-center-context
layout: provider
modified: '2026-11-18'
name: Link Center
nav: Providers
network: true
overview: 'Link Center publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include QR Codes, Short Links, Dynamic URLs, Analytics, and Pay-as-you-go.


  The Link Center catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Link Center''s developer surface includes pricing, API reference, and 16 more developer resources.'
plans:
- name: Link Center Plans Pricing
  plan_count: 4
  slug: mylink-center-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Link Center API Rules
  rule_count: 46
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 5
  slug: mylink-center-rules
score:
  band: thin
  composite: 27.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.08
  coverage:
    artifact_dirs: 19
    catalog_earned: 55.8
    catalog_earned_first_party: 12.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 17.5
    developer_ergonomics: 8.7
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.1
  provenance:
    conformance: first-party
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Link Center Domain Security
  slug: mylink-center-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: mylink-center-create-link-and-qr
  slug: mylink-center-create-link-and-qr
  url: https://artifacts.apis.io/mylink-center/skills/mylink-center-create-link-and-qr.md
slug: mylink-center
tags:
- QR Codes
- Short Links
- Dynamic URLs
- Analytics
- Pay-as-you-go
website: https://mylink.center/
---
