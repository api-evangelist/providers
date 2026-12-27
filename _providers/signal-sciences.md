---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
  score: 3.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Signal Sciences Core API (now the Fastly Next-Gen WAF control-plane API) is a REST API served at https://dashboard.signalsciences.net/api/v0 that lets developers manage the Next-Gen WAF programmat
  name: Signal Sciences Core API
  slug: core-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.signalsciences.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.fastly.com/documentation/signalsciences/
- group: docs
  title: ''
  type: Documentation
  url: https://www.fastly.com/documentation/signalsciences/
- group: docs
  title: ''
  type: APIReference
  url: https://www.fastly.com/documentation/reference/api/ngwaf/
- group: auth
  href: https://artifacts.apis.io/signal-sciences/authentication/signal-sciences-authentication.yml
  title: ''
  type: Authentication
  url: authentication/signal-sciences-authentication.yml
- group: design
  href: https://artifacts.apis.io/signal-sciences/conventions/signal-sciences-conventions.yml
  title: ''
  type: Conventions
  url: conventions/signal-sciences-conventions.yml
- group: design
  href: https://artifacts.apis.io/signal-sciences/errors/signal-sciences-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/signal-sciences-problem-types.yml
- group: auth
  href: https://artifacts.apis.io/signal-sciences/security/signal-sciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/signal-sciences-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/signal-sciences/well-known/signal-sciences-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/signal-sciences-well-known.yml
- group: agent
  href: https://artifacts.apis.io/signal-sciences/llms/signal-sciences-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/signal-sciences-llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/signalsciences
created: '2026-07-17'
description: Signal Sciences is a web application and API protection (WAAP) company whose Next-Gen Web Application Firewall (WAF) and Runtime Application Self-Protection (RASP) defend web apps, APIs, and microservices against the OWASP Top 10, account takeover, and malicious bots without the tuning burden of legacy WAFs. Founded in 2014 by Andrew Peterson, Nick Galbreath, and Zane Lackey and backed by CRV, Index Ventures, and others, Signal Sciences was acquired by Fastly in October 2020 for approximately $775M and is now sold as the Fastly Next-Gen WAF. The product retains its own control plane and REST API at dashboard.signalsciences.net/api/v0, which remains live for existing customers and lets developers programmatically manage corps, sites, requests, events, custom signals, rules, redactions, lists, rate-limited sources, thresholds, virtual patches, and workspace alerts. Product documentation now lives on the Fastly developer documentation site.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/signal-sciences.png
layout: provider
modified: '2026-07-21'
name: Signal Sciences
nav: Providers
network: true
overview: 'Signal Sciences is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Web Application Firewall, WAF, and API Security.


  Signal Sciences'' developer surface includes documentation, API reference, authentication, and 8 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 11.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.73
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 10.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Signal Sciences Authentication
  slug: signal-sciences-authentication
  summary_line: token · 2 schemes
- kind: domain-security
  name: Signal Sciences Domain Security
  slug: signal-sciences-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: signal-sciences
tags:
- Company
- Security
- Web Application Firewall
- WAF
- API Security
- RASP
- Application Security
- Bot Protection
website: https://www.signalsciences.com/
---
