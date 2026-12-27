---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/surecam/llms/surecam-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/surecam-llms.txt
- group: agent
  href: https://artifacts.apis.io/surecam/well-known/surecam-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/surecam-well-known.yml
- group: other
  href: https://artifacts.apis.io/surecam/hosts/surecam-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/surecam-hosts.yml
- group: other
  href: https://artifacts.apis.io/surecam/vendors/surecam-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/surecam-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://surecam.com/terms-and-conditions/
- group: operate
  title: ''
  type: Support
  url: https://help.surecam.com/en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://surecam.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://surecam.com/pricing
- group: start
  title: ''
  type: Login
  url: https://view.surecam.com/login
- group: company
  title: ''
  type: Blog
  url: https://blog.surecam.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.surecam.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SureCam
- group: auth
  href: https://artifacts.apis.io/surecam/security/surecam-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/surecam-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://surecam.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://surecam.com/mcp
  - status: 200
    url: https://surecam.com
  reason: no-developer-program
  state: none
created: '2026-12-22'
description: Surecam provides AI-powered dash cams and GPS tracking solutions for fleet management, offering video-first telematics, driver coaching, live streaming, and cloud storage to help businesses protect, monitor, and optimize their vehicle fleets. Their platform integrates with popular fleet software and delivers actionable insights for safety and efficiency.
image: https://surecam.com/hubfs/Surecam%20Logo.png
layout: provider
modified: '2026-12-22'
name: Surecam
nav: Providers
network: true
overview: 'Surecam is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fleet Management, Artificial Intelligence, Dash Cams, and GPS Tracking.


  Surecam''s developer surface includes support, pricing, engineering blog, documentation, and 10 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 16.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.51
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Surecam Domain Security
  slug: surecam-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: surecam
tags:
- Company
- Fleet Management
- Artificial Intelligence
- Dash Cams
- GPS Tracking
website: https://surecam.com
---
