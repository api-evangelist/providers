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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Endpoint security API (no public spec found)
  name: RocketCore API
  slug: rocketcore-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/rocket-core-com/llms/rocket-core-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rocket-core-com-llms.txt
- group: other
  href: https://artifacts.apis.io/rocket-core-com/hosts/rocket-core-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rocket-core-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/rocket-core-com/vendors/rocket-core-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rocket-core-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rocket-core.com/legal/terms/
- group: operate
  title: ''
  type: StatusPage
  url: https://rocket-core.com/status/
- group: start
  title: ''
  type: SignUp
  url: https://security.rocket-core.com/app/signup?ref=site-home-hero
- group: auth
  title: ''
  type: Security
  url: https://rocket-core.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rocket-core.com/legal/privacy/
- group: auth
  href: https://artifacts.apis.io/rocket-core-com/security/rocket-core-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rocket-core-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rocket-core.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.rocket-core.com/
coverage:
  checked: '2026-11-23'
  detail: No public OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec was found despite probing known API hosts.
  evidence:
  - status: host-unresolved
    url: https://api.rocket-core.com/openapi.json
  - status: 200
    url: https://rocket-core.com/security/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: RocketCore provides endpoint security solutions tailored for small businesses on Windows and Linux. Their detect‑only approach keeps evidence off the machine, offering a free trial and self‑funded development from Portland, Tennessee. The platform includes ADP features, honeypot‑derived threat intelligence, and comprehensive logging to help organizations detect changes, keep evidence safe, and respond to incidents.
image: https://rocket-core.com/assets/og-default.png
layout: provider
modified: '2026-11-23'
name: RocketCore
nav: Providers
network: true
overview: 'RocketCore is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Security, Small Business, Cybersecurity, and Open Source.


  RocketCore''s developer surface includes signup flow, engineering blog, and 9 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 14.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.81
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.8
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
  name: RocketCore Domain Security
  slug: rocket-core-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rocket-core-com
tags:
- Security
- Small Business
- Cybersecurity
- Open Source
website: https://rocket-core.com/
---
