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
    agent_card: flavored
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Static read‑only public JSON resources providing knowledge data.
  name: SHAR Production public knowledge API
  slug: shar-production-public-knowledge-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/sharprod-com/plans/sharprod-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sharprod-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sharprod-com/json-ld/sharprod-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sharprod-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/sharprod-com/vocabulary/sharprod-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sharprod-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sharprod-com/data-model/sharprod-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sharprod-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/sharprod-com/conformance/sharprod-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sharprod-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sharprod-com/llms/sharprod-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sharprod-com-llms.txt
- group: other
  href: https://artifacts.apis.io/sharprod-com/a2a/sharprod-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/sharprod-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/sharprod-com/well-known/sharprod-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sharprod-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/sharprod-com/hosts/sharprod-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sharprod-com-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sharprod.com/privacy.html
- group: commercial
  title: ''
  type: Pricing
  url: https://sharprod.com/pricing/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SHARProduction
- group: docs
  title: ''
  type: Documentation
  url: https://sharprod.com/guides/
- group: auth
  href: https://artifacts.apis.io/sharprod-com/security/sharprod-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sharprod-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sharprod.com/
created: '2026-11-24'
description: SHAR Production is a boutique AI‑enhanced video production company offering CGI, 3D, and full‑cycle video services for brands and businesses. They provide concept development, shooting, AI‑driven CGI, editing, sound, and multi‑platform versions, delivering tailored advertising, product, and B2B videos.
image: https://sharprod.com/assets/images/cases/case-1/cover.jpeg
jsonld:
- class_count: 2
  name: Sharprod Com Context
  property_count: 30
  slug: sharprod-com-context
layout: provider
modified: '2026-11-24'
name: SHAR Production
nav: Providers
network: true
overview: 'SHAR Production is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Video Production, Artificial Intelligence, CGI, Marketing, and B2B.


  The SHAR Production catalog on APIs.io includes 1 JSON-LD context.


  SHAR Production''s developer surface includes pricing, documentation, and 13 more developer resources.'
plans:
- name: SHAR Production Plans Pricing
  plan_count: 31
  slug: sharprod-com-plans-pricing
random_paper: 31
score:
  band: emerging
  composite: 22.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.79
      facet: regulatory
      mean: 15.1
      score: 9.8
      weight: 0.15
    base: 23.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.77
  coverage:
    artifact_dirs: 15
    catalog_earned: 58.3
    catalog_earned_first_party: 12.0
    catalog_gap: 56.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 8.3
    contract_quality: 12.7
    developer_ergonomics: 9.3
    discoverability: 83.9
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.8
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SHAR Production Domain Security
  slug: sharprod-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: sharprod-com
tags:
- Video Production
- Artificial Intelligence
- CGI
- Marketing
- B2B
website: https://sharprod.com/
---
