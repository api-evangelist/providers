---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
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
api_count: 0
artifact_total: 2
common:
- group: build
  href: https://artifacts.apis.io/grokker/integrations/grokker-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/grokker-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/grokker/well-known/grokker-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/grokker-well-known.yml
- group: other
  href: https://artifacts.apis.io/grokker/hosts/grokker-hosts.yml
  title: ''
  type: Hosts
  url: hosts/grokker-hosts.yml
- group: other
  href: https://artifacts.apis.io/grokker/vendors/grokker-vendors.yml
  title: ''
  type: Vendors
  url: vendors/grokker-vendors.yml
- group: auth
  href: https://artifacts.apis.io/grokker/security/grokker-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grokker-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.grokker.com/
- group: company
  title: ''
  type: Blog
  url: https://www.grokker.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.grokker.com/press
- group: operate
  title: ''
  type: Support
  url: https://support.grokker.com/hc/en-us
- group: start
  title: ''
  type: Login
  url: https://grokker.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://grokker.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://grokker.com/privacy
- group: company
  title: ''
  type: Careers
  url: https://www.grokker.com/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.grokker.com/demo
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/grokker
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/grokker
created: '2026-12-16'
description: Grokker (Grokker, Inc., San Jose, California) is a corporate wellbeing platform that combines on-demand video content (its site describes it as award-winning, including yoga, fitness and cooking classes) with community engagement and challenges to improve employee physical, emotional and financial health. Backed by First Round Capital. No public developer API or API documentation is advertised on its website.
image: https://www.grokker.com/hubfs/Grokker-wellbeing-modern-workforce-og.png
layout: provider
modified: '2026-12-16'
name: Grokker
nav: Providers
network: true
overview: 'Grokker is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Corporate Wellness, Employee Wellbeing, Health and Fitness, and Video-Content.


  Grokker''s developer surface includes engineering blog, support, and 14 more developer resources.'
plans:
- name: Grokker Plans Pricing
  plan_count: 0
  slug: grokker-plans-pricing
random_paper: 37
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.42
      facet: regulatory
      mean: 12.1
      score: 14.9
      weight: 0.15
    base: 11.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.36
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.3
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 14.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Grokker Domain Security
  slug: grokker-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: grokker
tags:
- Company
- Corporate Wellness
- Employee Wellbeing
- Health and Fitness
- Video-Content
- Mental Health
- Employee Benefits
website: https://www.grokker.com/
---
