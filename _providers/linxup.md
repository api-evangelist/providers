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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/linxup/plans/linxup-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/linxup-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/linxup/llms/linxup-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/linxup-llms.txt
- group: other
  href: https://artifacts.apis.io/linxup/hosts/linxup-hosts.yml
  title: ''
  type: Hosts
  url: hosts/linxup-hosts.yml
- group: other
  href: https://artifacts.apis.io/linxup/vendors/linxup-vendors.yml
  title: ''
  type: Vendors
  url: vendors/linxup-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.linxup.com/about/terms
- group: operate
  title: ''
  type: Support
  url: https://www.linxup.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.linxup.com/about/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.linxup.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.linxup.com/newsroom
- group: company
  title: ''
  type: Blog
  url: https://www.linxup.com/blog
- group: auth
  href: https://artifacts.apis.io/linxup/security/linxup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linxup-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://linxup.com/
- group: commercial
  href: https://artifacts.apis.io/linxup/terms/linxup-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/linxup-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/linxup/privacy/linxup-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/linxup-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/linxup/eligibility/linxup-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/linxup-eligibility.yml
coverage:
  checked: '2026-10-28'
  detail: The website provides only marketing pages and no machine‑readable API documentation.
  evidence:
  - status: 200
    url: https://www.linxup.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: Linxup provides GPS fleet tracking, dash cam solutions, and asset management tools for businesses. Their platform offers real‑time vehicle location, driver safety monitoring, equipment tracking, and compliance reporting, helping companies improve operational efficiency and reduce costs. The service includes a web portal and mobile apps for fleet managers to activate devices, view dashboards, and integrate with third‑party systems.
image: https://www.linxup.com/site/templates/images/og-default.jpg
layout: provider
modified: '2026-10-28'
name: Linxup
nav: Providers
network: true
overview: 'Linxup is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include GPS, Fleet Tracking, Dash Cams, Asset Management, and Transportation.


  Linxup''s developer surface includes support, pricing, engineering blog, and 12 more developer resources.'
plans:
- name: Linxup Plans Pricing
  plan_count: 4
  slug: linxup-plans-pricing
random_paper: 32
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 19.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.46
  coverage:
    artifact_dirs: 14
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
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 18.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/linxup/linxup-2026-11-03T134921.png
security:
- kind: domain-security
  name: Linxup Domain Security
  slug: linxup-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: linxup
tags:
- GPS
- Fleet Tracking
- Dash Cams
- Asset Management
- Transportation
website: https://linxup.com/
---
