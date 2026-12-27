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
- group: other
  href: https://artifacts.apis.io/deterrence/hosts/deterrence-hosts.yml
  title: ''
  type: Hosts
  url: hosts/deterrence-hosts.yml
- group: other
  href: https://artifacts.apis.io/deterrence/vendors/deterrence-vendors.yml
  title: ''
  type: Vendors
  url: vendors/deterrence-vendors.yml
- group: auth
  href: https://artifacts.apis.io/deterrence/security/deterrence-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deterrence-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://deterrence.com
- group: auth
  title: ''
  type: Security
  url: https://deterrence.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://deterrence.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://deterrence.com/blog
- group: company
  title: ''
  type: News
  url: https://deterrence.com/news
- group: company
  title: ''
  type: Careers
  url: https://deterrence.com/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/deterrencedefense
- group: other
  href: https://artifacts.apis.io/deterrence/privacy/deterrence-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/deterrence-privacy-policy.yml
coverage:
  checked: '2026-10-23'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract found on the provider's API host.
  evidence:
  - status: 0
    url: https://api.deterrence.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-23'
description: Deterrence is a security-focused company that provides advanced threat detection and response solutions for enterprises. Their platform integrates real-time analytics, automated incident response, and threat intelligence to help organizations mitigate cyber risks and protect critical assets. Deterrence emphasizes privacy, compliance, and customizable security policies tailored to various industry needs.
image: https://deterrence.com/og.png
layout: provider
modified: '2026-10-23'
name: Deterrence
nav: Providers
network: true
overview: 'Deterrence is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Security, Defense, Manufacturing, Artificial Intelligence, and Automation.


  Deterrence''s developer surface includes engineering blog, product news, and 9 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 8.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.14
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 9.5
  previous_composite: 8.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/deterrence/deterrence-2026-11-03T130550.png
security:
- kind: domain-security
  name: Deterrence Domain Security
  slug: deterrence-domain-security
  summary_line: TLSv1.3 · HSTS
slug: deterrence
tags:
- Security
- Defense
- Manufacturing
- Artificial Intelligence
- Automation
website: https://deterrence.com
---
