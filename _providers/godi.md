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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: documented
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/godi/plans/godi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/godi-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/godi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/godi/llms/godi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/godi-llms.txt
- group: other
  href: https://artifacts.apis.io/godi/hosts/godi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/godi-hosts.yml
- group: other
  href: https://artifacts.apis.io/godi/vendors/godi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/godi-vendors.yml
- group: auth
  href: https://artifacts.apis.io/godi/security/godi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/godi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://godi.ai
- group: docs
  title: ''
  type: Documentation
  url: https://godi.ai/en
- group: commercial
  title: ''
  type: Pricing
  url: https://godi.ai/en/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://godi.ai/en/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://godi.ai/en/legal
- group: company
  title: ''
  type: Blog
  url: https://godi.ai/en/blog
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://godi.ai
  - status: 403
    url: https://equityzen.com/company/godi
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: Godi.AI provides AI consulting and implementation services for enterprises, helping them adopt and integrate artificial intelligence solutions into their operations. They offer short‑term missions to assess needs, build prototypes, and deliver measurable results, focusing on practical, low‑risk deployments that align with business goals. Their services include strategy, data preparation, model development, and change management, targeting companies that lack internal AI expertise.
image: https://godi.ai/og/home-es?v=1
layout: provider
modified: '2026-12-02'
name: Godi.AI
nav: Providers
network: true
overview: 'Godi.AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Consulting, Enterprise, and Services.


  Godi.AI''s developer surface includes documentation, pricing, engineering blog, and 9 more developer resources.'
plans:
- name: Godi.AI Plans Pricing
  plan_count: 4
  slug: godi-plans-pricing
random_paper: 19
score:
  band: emerging
  composite: 18.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 19.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.43
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 18.4
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/godi/godi-2026-12-08T212703.png
security:
- kind: domain-security
  name: Godi.AI Domain Security
  slug: godi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: godi
tags:
- Company
- Artificial Intelligence
- Consulting
- Enterprise
- Services
website: https://godi.ai
---
