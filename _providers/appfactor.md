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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/appfactor/plans/appfactor-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/appfactor-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/appfactor/hosts/appfactor-hosts.yml
  title: ''
  type: Hosts
  url: hosts/appfactor-hosts.yml
- group: other
  href: https://artifacts.apis.io/appfactor/vendors/appfactor-vendors.yml
  title: ''
  type: Vendors
  url: vendors/appfactor-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.appfactor.io/privacy-notice
- group: commercial
  title: ''
  type: Pricing
  url: https://www.appfactor.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.appfactor.io/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.appfactor.io/
- group: auth
  href: https://artifacts.apis.io/appfactor/security/appfactor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/appfactor-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.appfactor.io
- group: other
  href: https://artifacts.apis.io/appfactor/privacy/appfactor-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/appfactor-privacy-policy.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.appfactor.io
  reason: no-developer-program
  state: none
created: '2026-10-21'
description: AppFactor provides an agentic platform that discovers, assesses, modernizes, builds, deploys, and maintains enterprise software systems. The platform is self‑hosted and runs within a customer’s network, supporting regulated industries such as financial services, healthcare, government, retail, and manufacturing. It uses AI agents to automate SDLC steps while engineers retain governance through approval gates.
image: https://cdn.prod.website-files.com/67dac14729b1734516151fa9/67ec2f20d2486a56be065aa0_OG%207.jpg
layout: provider
modified: '2026-10-21'
name: AppFactor
nav: Providers
network: true
overview: 'AppFactor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Enterprise Software, Legacy Modernization, AI Agents, Self-Hosted, and Regulated Industries.


  AppFactor''s developer surface includes pricing, engineering blog, documentation, and 7 more developer resources.'
plans:
- name: AppFactor Plans Pricing
  plan_count: 4
  slug: appfactor-plans-pricing
random_paper: 0
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 15.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.2
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/appfactor/appfactor-2026-11-03T121025.png
security:
- kind: domain-security
  name: AppFactor Domain Security
  slug: appfactor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: appfactor
tags:
- Enterprise Software
- Legacy Modernization
- AI Agents
- Self-Hosted
- Regulated Industries
- Software Maintenance
website: https://www.appfactor.io
---
