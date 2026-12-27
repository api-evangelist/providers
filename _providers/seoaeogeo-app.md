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
- description: API for SEO·AEO·GEO platform providing AI-driven SEO, AEO, and GEO auditing tools. Documentation is available at the pricing page, but no machine‑readable contract was found.
  name: SEO·AEO·GEO API
  slug: seoaeogeo-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/seoaeogeo-app/plans/seoaeogeo-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/seoaeogeo-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/seoaeogeo-app/llms/seoaeogeo-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/seoaeogeo-app-llms.txt
- group: other
  href: https://artifacts.apis.io/seoaeogeo-app/hosts/seoaeogeo-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/seoaeogeo-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/seoaeogeo-app/vendors/seoaeogeo-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/seoaeogeo-app-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://seoaeogeo.app/ai-visibility/statuspage.io
- group: start
  title: ''
  type: SignUp
  url: https://seoaeogeo.app/ai-visibility/register.it
- group: auth
  href: https://artifacts.apis.io/seoaeogeo-app/security/seoaeogeo-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seoaeogeo-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://seoaeogeo.app/
- group: docs
  title: ''
  type: Documentation
  url: https://seoaeogeo.app/about
- group: commercial
  title: ''
  type: Pricing
  url: https://seoaeogeo.app/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://seoaeogeo.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://seoaeogeo.app/privacy
- group: company
  title: ''
  type: Blog
  url: https://seoaeogeo.app/blogs
created: '2026-11-24'
description: SEO·AEO·GEO provides AI-driven SEO, AEO, and GEO auditing tools for agencies and businesses. Their platform offers automated visibility checks, technical readiness inspections, and AI citation analysis to help improve search engine performance and compliance. Services include AI visibility audits, schema validation, and custom reporting, targeting agencies, marketers, and developers seeking to optimize their online presence.
image: https://seoaeogeo.app/opengraph-image
layout: provider
modified: '2026-11-24'
name: SEO·AEO·GEO
nav: Providers
network: true
overview: 'SEO·AEO·GEO is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include SEO, Artificial Intelligence, Auditing, Marketing, and Agency.


  SEO·AEO·GEO''s developer surface includes signup flow, documentation, pricing, engineering blog, and 9 more developer resources.'
plans:
- name: SEO·AEO·GEO Plans Pricing
  plan_count: 4
  slug: seoaeogeo-app-plans-pricing
random_paper: 37
score:
  band: emerging
  composite: 22.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 22.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.18
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SEO·AEO·GEO Domain Security
  slug: seoaeogeo-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: seoaeogeo-app
tags:
- SEO
- Artificial Intelligence
- Auditing
- Marketing
- Agency
website: https://seoaeogeo.app/
---
