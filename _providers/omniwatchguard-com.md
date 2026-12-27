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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation for OmniWatchGuard monitoring service.
  name: OmniWatchGuard API
  slug: omniwatchguard-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/omniwatchguard-com/plans/omniwatchguard-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/omniwatchguard-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/omniwatchguard-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/omniwatchguard-com/llms/omniwatchguard-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/omniwatchguard-com-llms.txt
- group: other
  href: https://artifacts.apis.io/omniwatchguard-com/hosts/omniwatchguard-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/omniwatchguard-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/omniwatchguard-com/vendors/omniwatchguard-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/omniwatchguard-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://omniwatchguard.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://omniwatchguard.com/privacy
- group: start
  title: ''
  type: Login
  url: https://omniwatchguard.com/auth/login
- group: docs
  title: ''
  type: Documentation
  url: https://omniwatchguard.com/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://omniwatchguard.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://omniwatchguard.com/blog
- group: auth
  href: https://artifacts.apis.io/omniwatchguard-com/security/omniwatchguard-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/omniwatchguard-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://omniwatchguard.com/
coverage:
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://omniwatchguard.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-19'
description: OmniWatchGuard is an automated website monitoring service based in Romania, developed by ISOCONSULT SRL. It continuously checks selected web pages for changes in text, price, stock, SEO elements, API/JSON responses, and SSL certificates, summarizing significant changes with AI-generated alerts sent via email, Slack, Discord, or Telegram. Plans start at 9 EUR/month with a free 10‑day trial, offering varying monitoring frequencies and alert channels. The platform respects robots.txt and does not bypass anti‑bot protections.
image: https://omniwatchguard.com/og-image.jpg
layout: provider
modified: '2026-11-19'
name: OmniWatchGuard
nav: Providers
network: true
overview: 'OmniWatchGuard is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Monitoring, Automation, Alerts, Romania, and Software-as-a-Service.


  OmniWatchGuard''s developer surface includes documentation, changelog, engineering blog, and 10 more developer resources.'
plans:
- name: OmniWatchGuard Plans Pricing
  plan_count: 3
  slug: omniwatchguard-com-plans-pricing
random_paper: 25
score:
  band: emerging
  composite: 21.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 22.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.68
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 64.3
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - romania
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.7
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OmniWatchGuard Domain Security
  slug: omniwatchguard-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: omniwatchguard-com
tags:
- Monitoring
- Automation
- Alerts
- Romania
- Software-as-a-Service
website: https://omniwatchguard.com/
---
