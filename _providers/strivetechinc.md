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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/strivetechinc/plans/strivetechinc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/strivetechinc-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/strivetechinc/llms/strivetechinc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/strivetechinc-llms.txt
- group: agent
  href: https://artifacts.apis.io/strivetechinc/well-known/strivetechinc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/strivetechinc-well-known.yml
- group: other
  href: https://artifacts.apis.io/strivetechinc/hosts/strivetechinc-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/strivetechinc-hosts.yml
- group: auth
  href: https://artifacts.apis.io/strivetechinc/security/strivetechinc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/strivetechinc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://strive.tech/
- group: company
  title: ''
  type: About
  url: https://strive.tech/about/
- group: company
  title: ''
  type: Blog
  url: https://strive.tech/blog/
- group: operate
  title: ''
  type: Support
  url: https://strive.tech/support/
- group: operate
  title: ''
  type: Contact
  url: https://strive.tech/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://strive.tech/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://strive.tech/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/strive-tech
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/StriveTechInc
created: '2026-12-22'
description: STRIVE Tech, Inc. (STRIVE) builds STRIVE Elite, a wearable intelligent-apparel and data platform that measures muscle load, activation, strain and fatigue to give elite athletes, trainers and teams actionable insights to optimize performance, recover faster and reduce injury risk. Its clients include NCAA, NBA, NFL, EPL and MLS teams, the U.S. Military and physical therapy clinics. No public developer API is published on its site.
image: https://i0.wp.com/strive.tech/wp-content/uploads/2021/11/platform-white.jpg
layout: provider
modified: '2026-12-24'
name: STRIVE Tech
nav: Providers
network: true
overview: 'STRIVE Tech is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wearables, Sports Technology, Athlete Performance, and Muscle Monitoring.


  STRIVE Tech''s developer surface includes engineering blog, support, and 12 more developer resources.'
plans:
- name: STRIVE Tech Plans Pricing
  plan_count: 4
  slug: strivetechinc-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: STRIVE Tech Rate Limits
  slug: strivetechinc-rate-limits
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 15.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.48
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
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
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: STRIVE Tech Domain Security
  slug: strivetechinc-domain-security
  summary_line: TLSv1.3 · DMARC
slug: strivetechinc
tags:
- Company
- Wearables
- Sports Technology
- Athlete Performance
- Muscle Monitoring
- Smart Apparel
- Injury Prevention
website: https://strive.tech/
---
