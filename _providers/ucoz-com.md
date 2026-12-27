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
    agent_skills: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/ucoz-com/plans/ucoz-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ucoz-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/ucoz-com/llms/ucoz-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ucoz-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/ucoz-com/well-known/ucoz-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ucoz-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ucoz-com/hosts/ucoz-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ucoz-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ucoz.com/terms/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ucoz.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ucoz.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ucoz.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://security.ucoz.com/news/?page2
- group: start
  title: ''
  type: Login
  url: https://www.ucoz.com/login
- group: company
  title: ''
  type: Blog
  url: https://blog.ucoz.com/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.ucoz.com/
- group: auth
  href: https://artifacts.apis.io/ucoz-com/security/ucoz-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ucoz-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ucoz.com/
coverage:
  checked: '2026-11-27'
  detail: No public API contracts or documentation were found on the provider's sites.
  evidence:
  - status: 200
    url: https://dev.ucoz.com/
  reason: not-a-software-company
  state: none
created: '2026-11-27'
description: uCoz is a website building platform founded in 2005 that offers free and paid tools for creating websites, online shops, blogs, forums, and AI‑driven applications. Users can build and manage sites with customizable templates, e‑commerce features, subscription modules, and integrate external services via APIs and server‑side scripts. The platform also provides AI assistants, Telegram bot integration, and multilingual support, catering to individuals and businesses worldwide.
image: https://www.ucoz.com/ucoz/landing/dist/img/og-image.png
layout: provider
modified: '2026-11-27'
name: uCoz
nav: Providers
network: true
overview: 'uCoz is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Website Builder, Software-as-a-Service, E-Commerce, Artificial Intelligence, and Multilingual.


  uCoz''s developer surface includes pricing, engineering blog, documentation, and 11 more developer resources.'
plans:
- name: uCoz Plans Pricing
  plan_count: 6
  slug: ucoz-com-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 21.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 22.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.93
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.9
  provenance: null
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
security:
- kind: domain-security
  name: uCoz Domain Security
  slug: ucoz-com-domain-security
  summary_line: TLSv1.2 · DMARC
slug: ucoz-com
tags:
- Website Builder
- Software-as-a-Service
- E-Commerce
- Artificial Intelligence
- Multilingual
website: https://ucoz.com/
---
