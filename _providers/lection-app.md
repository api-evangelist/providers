---
access_model:
  confidence: low
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: true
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
    event_surface_described: documented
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
  score: 22.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/lection-app/plans/lection-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lection-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/lection-app/llms/lection-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lection-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/lection-app/well-known/lection-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lection-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/lection-app/hosts/lection-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lection-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/lection-app/vendors/lection-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lection-app-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.lection.app/tutorials/webhooks
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lection.app/pricing
- group: start
  title: ''
  type: Login
  url: https://www.lection.app/login
- group: auth
  href: https://artifacts.apis.io/lection-app/security/lection-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lection-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lection.app/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lection.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lection.app/terms
- group: operate
  title: ''
  type: Support
  url: https://www.lection.app/support
- group: company
  title: ''
  type: Blog
  url: https://www.lection.app/blogs
- group: docs
  title: ''
  type: Documentation
  url: https://www.lection.app/about
created: '2026-11-15'
description: Lection provides AI‑enhanced web‑scraping tools that turn any website into structured data. It offers a suite of browser extensions and cloud‑based exporters for platforms like Google Sheets, Zapier, Make, and ChatGPT. The company publishes practical guides, comparisons, and research to help teams responsibly extract web data, emphasizing transparency, evidence‑based methods, and compliance with privacy standards. Lection aims to make web data useful without requiring custom API development, supporting both free task‑specific tools and paid plans for teams.
image: https://www.lection.app/images/og-default.png
layout: provider
modified: '2026-11-15'
name: Lection
nav: Providers
network: true
overview: 'Lection is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Web Scraping, AI Tools, Data Extraction, Automation, and Chrome Extension.


  Lection''s developer surface includes pricing, support, engineering blog, documentation, and 11 more developer resources.'
plans:
- name: Lection Plans Pricing
  plan_count: 3
  slug: lection-app-plans-pricing
random_paper: 36
score:
  band: emerging
  composite: 22.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 22.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.24
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lection-app/lection-app-2026-12-08T224234.png
security:
- kind: domain-security
  name: Lection Domain Security
  slug: lection-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lection-app
tags:
- Web Scraping
- AI Tools
- Data Extraction
- Automation
- Chrome Extension
website: https://www.lection.app/
---
