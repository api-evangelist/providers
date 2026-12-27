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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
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
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public API for Seline Analytics providing analytics data endpoints.
  name: Seline API
  slug: seline-api
- baseURL: https://api.seline.com
  baseurl_source: declared
  description: 'Seline Analytics API as documented publicly: 19 operations. Contract generated from the documentation by API Evangelist (2026-11-24); not the provider''s own document.'
  name: Seline Analytics API
  slug: seline-com-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/seline-com/plans/seline-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/seline-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/seline-com/rules/seline-com-rules.yml
  title: ''
  type: Spectral
  url: rules/seline-com-rules.yml
- group: design
  href: https://artifacts.apis.io/seline-com/vocabulary/seline-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/seline-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/seline-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/seline-com/conformance/seline-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/seline-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/seline-com/llms/seline-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/seline-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/seline-com/well-known/seline-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/seline-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/seline-com/hosts/seline-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/seline-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/seline-com/vendors/seline-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/seline-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://seline.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://seline.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://seline.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.seline.com/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://seline.com/docs
- group: company
  title: ''
  type: Blog
  url: https://seline.com/blog
- group: auth
  href: https://artifacts.apis.io/seline-com/security/seline-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seline-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://seline.com/
coverage:
  checked: '2026-11-24'
  detail: Public API documentation lists a base URL but no OpenAPI or other machine-readable contract is available.
  evidence:
  - status: 200
    url: https://seline.com/api/overview
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Seline Analytics provides a simple, actionable alternative to Google Analytics, offering easy-to-use web analytics without cookie consent hurdles. Founded by a small independent team in Poland, Seline delivers real‑time visitor tracking, funnel analysis, and revenue insights for startups, SaaS, e‑commerce, and agencies. The platform emphasizes privacy, simplicity, and quick setup, enabling businesses to understand traffic and conversions without complex configurations.
image: https://seline.com/_next/static/media/seline-og.0rw-3ss980kwf.png
layout: provider
modified: '2026-11-24'
name: Seline Analytics
nav: Providers
network: true
overview: 'Seline Analytics is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Analytics, Web, Privacy, and Software-as-a-Service.


  The Seline Analytics catalog on APIs.io includes 1 Spectral governance ruleset.


  Seline Analytics'' developer surface includes pricing, documentation, engineering blog, and 14 more developer resources.'
plans:
- name: Seline Analytics Plans Pricing
  plan_count: 12
  slug: seline-com-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: Seline Analytics API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: seline-com-rules
score:
  band: thin
  composite: 30.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 30.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.87
  coverage:
    artifact_dirs: 18
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 13.5
    developer_ergonomics: 17.9
    discoverability: 83.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Seline Analytics Domain Security
  slug: seline-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: seline-com
tags:
- Company
- Analytics
- Web
- Privacy
- Software-as-a-Service
website: https://seline.com/
---
