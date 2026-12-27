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
- description: AI‑powered job application assistant API
  name: Litjob API
  slug: litjob-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/getlitjob-com/plans/getlitjob-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getlitjob-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/getlitjob-com/llms/getlitjob-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getlitjob-com-llms.txt
- group: other
  href: https://artifacts.apis.io/getlitjob-com/hosts/getlitjob-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getlitjob-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getlitjob-com/vendors/getlitjob-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getlitjob-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://getlitjob.com/auth/login
- group: auth
  href: https://artifacts.apis.io/getlitjob-com/security/getlitjob-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getlitjob-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getlitjob.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://getlitjob.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getlitjob.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getlitjob.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://getlitjob.com/blog
- group: operate
  title: ''
  type: Support
  url: https://getlitjob.com/contact
created: '2026-11-09'
description: Litjob is an AI‑powered job application assistant that helps users find suitable positions, tailors their CVs and cover letters, and enables application via WhatsApp. The platform integrates with LinkedIn, Workday, Greenhouse and other ATSs, offering a personal AI team to automate discovery, scoring, and document customization, while keeping user data private and requiring no password sharing.
image: https://getlitjob.com/opengraph-image?09e0e5082b0308ca
layout: provider
modified: '2026-11-09'
name: Litjob
nav: Providers
network: true
overview: 'Litjob is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Job Search, Artificial Intelligence, Resume Tailoring, Chrome Extension, and WhatsApp.


  Litjob''s developer surface includes pricing, engineering blog, support, and 9 more developer resources.'
plans:
- name: Litjob Plans Pricing
  plan_count: 5
  slug: getlitjob-com-plans-pricing
random_paper: 8
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 21.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.98
  coverage:
    artifact_dirs: 11
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getlitjob-com/getlitjob-com-2026-12-08T212118.png
security:
- kind: domain-security
  name: Litjob Domain Security
  slug: getlitjob-com-domain-security
  summary_line: TLSv1.3
slug: getlitjob-com
tags:
- Job Search
- Artificial Intelligence
- Resume Tailoring
- Chrome Extension
- WhatsApp
website: https://getlitjob.com/
---
