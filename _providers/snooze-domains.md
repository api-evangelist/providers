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
  href: https://artifacts.apis.io/snooze-domains/llms/snooze-domains-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/snooze-domains-llms.txt
- group: agent
  href: https://artifacts.apis.io/snooze-domains/well-known/snooze-domains-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/snooze-domains-well-known.yml
- group: other
  href: https://artifacts.apis.io/snooze-domains/hosts/snooze-domains-hosts.yml
  title: ''
  type: Hosts
  url: hosts/snooze-domains-hosts.yml
- group: other
  href: https://artifacts.apis.io/snooze-domains/vendors/snooze-domains-vendors.yml
  title: ''
  type: Vendors
  url: vendors/snooze-domains-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://snooze.domains/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://snooze.domains/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://snooze.domains/privacy
- group: start
  title: ''
  type: Login
  url: https://snooze.domains/login
- group: company
  title: ''
  type: Blog
  url: https://snooze.domains/domain/blog
- group: auth
  href: https://artifacts.apis.io/snooze-domains/security/snooze-domains-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/snooze-domains-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://snooze.domains/
coverage:
  checked: '2026-11-25'
  detail: snooze.domains provides a free domain monitoring service with no public API.
  evidence:
  - status: 200
    url: https://snooze.domains/
  reason: tenant-only
  state: none
created: '2026-11-24'
description: Snooze.domains offers a free service that monitors domain names you want but are currently taken. It watches the registry and sends email alerts when a domain expires, enters deletion, or becomes available for registration. Users can add domains individually or in bulk, and receive daily updates without needing an account. The platform aims to help users acquire desired domains as soon as they become free, supporting up to 100 domains at no cost.
layout: provider
modified: '2026-11-24'
name: snooze.domains
nav: Providers
network: true
overview: 'snooze.domains is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Domain Monitoring, Email Alerts, Expiring Domains, and Software-as-a-Service.


  snooze.domains'' developer surface includes engineering blog and 10 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 12.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.33
  coverage:
    artifact_dirs: 9
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 42.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.3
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
security:
- kind: domain-security
  name: snooze.domains Domain Security
  slug: snooze-domains-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: snooze-domains
tags:
- Domain Monitoring
- Email Alerts
- Expiring Domains
- Software-as-a-Service
website: https://snooze.domains/
---
