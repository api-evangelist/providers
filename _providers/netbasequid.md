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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/netbasequid/well-known/netbasequid-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/netbasequid-help-security.txt
- group: agent
  href: https://artifacts.apis.io/netbasequid/well-known/netbasequid-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/netbasequid-well-known.yml
- group: other
  href: https://artifacts.apis.io/netbasequid/hosts/netbasequid-hosts.yml
  title: ''
  type: Hosts
  url: hosts/netbasequid-hosts.yml
- group: other
  href: https://artifacts.apis.io/netbasequid/vendors/netbasequid-vendors.yml
  title: ''
  type: Vendors
  url: vendors/netbasequid-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.quid.com/en/
- group: auth
  title: ''
  type: Security
  url: https://www.quid.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.quid.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.quid.com/knowledge-hub/resource-library/blog
- group: docs
  title: ''
  type: Documentation
  url: https://help.quid.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/quid
- group: auth
  href: https://artifacts.apis.io/netbasequid/security/netbasequid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/netbasequid-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.quid.com
coverage:
  checked: '2026-12-17'
  detail: Docs at https://help.quid.com/en/ return HTML rendered via JavaScript with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://help.quid.com/en/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-16'
description: Quid provides an AI‑powered consumer and market intelligence platform that delivers data‑driven insights for brand monitoring, competitive analysis, consumer insights, predictive analytics, and product innovation. The service is aimed at industry leaders and teams across sectors such as consumer packaged goods, retail, media, pharmaceuticals, financial services, and travel.
layout: provider
modified: '2026-12-16'
name: Netbasequid
nav: Providers
network: true
overview: 'Netbasequid is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Consumer Intelligence, Market Intelligence, AI Platform, Brand Monitoring, and Competitive Analysis.


  Netbasequid''s developer surface includes support, engineering blog, documentation, and 9 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 15.1
      score: 13.4
      weight: 0.15
    base: 12.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.1
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Netbasequid Domain Security
  slug: netbasequid-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: netbasequid
tags:
- Consumer Intelligence
- Market Intelligence
- AI Platform
- Brand Monitoring
- Competitive Analysis
- Predictive Analytics
- Product Innovation
- Social Listening
website: https://www.quid.com
---
