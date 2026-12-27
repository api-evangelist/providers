---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Blueberry Pediatrics virtual pediatric care platform.
  name: Blueberry Pediatrics API
  slug: blueberry-pediatrics-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/blueberry-pediatrics/plans/blueberry-pediatrics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/blueberry-pediatrics-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/blueberry-pediatrics/well-known/blueberry-pediatrics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blueberry-pediatrics-well-known.yml
- group: other
  href: https://artifacts.apis.io/blueberry-pediatrics/hosts/blueberry-pediatrics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/blueberry-pediatrics-hosts.yml
- group: other
  href: https://artifacts.apis.io/blueberry-pediatrics/vendors/blueberry-pediatrics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/blueberry-pediatrics-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.blueberrypediatrics.com/t/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://support.blueberrypediatrics.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.blueberrypediatrics.com/t/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.blueberrypediatrics.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.blueberrypediatrics.com/login
- group: other
  title: ''
  type: Leadership
  url: https://blueberrypediatrics.com/about/team
- group: company
  title: ''
  type: Blog
  url: https://blueberrypediatrics.com/blog
- group: auth
  href: https://artifacts.apis.io/blueberry-pediatrics/security/blueberry-pediatrics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blueberry-pediatrics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://blueberrypediatrics.com
coverage:
  checked: '2026-12-11'
  detail: No public API documentation or machine‑readable contract was found on any discovered host.
  evidence:
  - status: 200
    url: https://app.blueberrypediatrics.com/
  reason: no-developer-program
  state: none
created: '2026-12-10'
description: Blueberry Pediatrics provides unlimited, on-demand 24/7 virtual pediatric care. Board‑certified pediatricians deliver telehealth consultations, developmental monitoring, and proactive health guidance, ensuring children receive timely medical attention and parents peace of mind. The service operates via a web and mobile platform, offering video visits, prescription management, and health tracking for families across the United States.
image: https://storage.googleapis.com/parentapp-193923/2025%20Marketing%20Photos/opengraph-2025-03.png
layout: provider
modified: '2026-12-10'
name: Blueberry Pediatrics
nav: Providers
network: true
overview: 'Blueberry Pediatrics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Telehealth, Pediatrics, Virtual Care, and Healthcare.


  Blueberry Pediatrics'' developer surface includes support, pricing, engineering blog, and 10 more developer resources.'
plans:
- name: Blueberry Pediatrics Plans Pricing
  plan_count: 2
  slug: blueberry-pediatrics-plans-pricing
random_paper: 1
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 12.1
      score: 13.1
      weight: 0.15
    base: 17.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.08
  coverage:
    artifact_dirs: 11
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.9
    operational_transparency: 0.0
  previous_composite: 18.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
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
  name: Blueberry Pediatrics Domain Security
  slug: blueberry-pediatrics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: blueberry-pediatrics
tags:
- Company
- Telehealth
- Pediatrics
- Virtual Care
- Healthcare
website: https://blueberrypediatrics.com
---
