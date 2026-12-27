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
api_count: 1
apis:
- description: API for Ohsnap monitoring service
  name: Ohsnap API
  slug: ohsnap-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/ohsnap-io/llms/ohsnap-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ohsnap-io-llms.txt
- group: other
  href: https://artifacts.apis.io/ohsnap-io/hosts/ohsnap-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ohsnap-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/ohsnap-io/vendors/ohsnap-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ohsnap-io-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://ohsnap.io/es/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.ohsnap.io/
- group: auth
  href: https://artifacts.apis.io/ohsnap-io/security/ohsnap-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ohsnap-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ohsnap.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ohsnap.io/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ohsnap.io/terms/
created: '2026-11-19'
description: Ohsnap provides simple, affordable website monitoring for individuals and small businesses. It sends instant SMS or WhatsApp alerts when a site goes down, offers a status page, downtime cost calculator, and a no‑dashboard, no‑code solution. Users can monitor up to five sites for free, with paid plans for more sites and advanced features. The service emphasizes ease of use, AI‑driven noise reduction, and transparent pricing.
image: https://ohsnap.io/images/og-default.png
layout: provider
modified: '2026-11-19'
name: Ohsnap
nav: Providers
network: true
overview: 'Ohsnap is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Monitoring, SMS, Alerts, Small Business, and Free.


  Ohsnap''s developer surface includes engineering blog, documentation, and 7 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.96
      facet: regulatory
      mean: 20.4
      score: 7.3
      weight: 0.15
    base: 10.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.33
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ohsnap Domain Security
  slug: ohsnap-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ohsnap-io
tags:
- Monitoring
- SMS
- Alerts
- Small Business
- Free
website: https://ohsnap.io/
---
