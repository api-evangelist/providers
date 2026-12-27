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
  band: human-only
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Haycion offers a platform API for managing workspaces, advisors, and AI‑assisted insights. Documentation is available at the Guides page.
  name: Haycion API
  slug: haycion-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/haycion-com/plans/haycion-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/haycion-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/haycion-com/llms/haycion-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/haycion-com-llms.txt
- group: other
  href: https://artifacts.apis.io/haycion-com/hosts/haycion-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/haycion-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://haycion.com/terms
- group: auth
  title: ''
  type: Security
  url: https://haycion.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://haycion.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://haycion.com/advisors/industry/media
- group: auth
  href: https://artifacts.apis.io/haycion-com/security/haycion-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/haycion-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://haycion.com/
- group: docs
  title: ''
  type: Documentation
  url: https://haycion.com/what-it-does
- group: commercial
  title: ''
  type: Pricing
  url: https://haycion.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://haycion.com/what-it-does
- group: operate
  title: ''
  type: Support
  url: https://haycion.com/
created: '2026-11-11'
description: Haycion provides a platform where consultants and agencies can create workspaces for each client, offering AI‑assisted visibility checks, competitor analysis, and automated profile publishing. Companies can discover advisors via specialization, industry, and location, and AI assistants like Claude and ChatGPT can read and cite these profiles. Plans range from a free starter tier to paid agency plans with weekly AI checks.
image: https://haycion.com/og/default.png
layout: provider
modified: '2026-11-11'
name: Haycion
nav: Providers
network: true
overview: 'Haycion is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Consulting, Marketplace, and Software-as-a-Service.


  Haycion''s developer surface includes documentation, pricing, getting-started guide, support, and 9 more developer resources.'
plans:
- name: Haycion Plans Pricing
  plan_count: 4
  slug: haycion-com-plans-pricing
random_paper: 31
score:
  band: emerging
  composite: 23.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 23.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.04
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/haycion-com/haycion-com-2026-12-08T214006.png
security:
- kind: domain-security
  name: Haycion Domain Security
  slug: haycion-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: haycion-com
tags:
- Company
- Artificial Intelligence
- Consulting
- Marketplace
- Software-as-a-Service
website: https://haycion.com/
---
