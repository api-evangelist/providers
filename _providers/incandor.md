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
    mcp_server: verified
    mcp_tool_quality: three_quarters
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
  score: 11.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/incandor/security/incandor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/incandor-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.incandor.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/incandor
- group: operate
  title: ''
  type: Support
  url: mailto:info@incandor.com
created: '2026-07-17'
description: Incandor is a San Francisco based Y Combinator (Spring 2026) startup building behavioral intelligence infrastructure for fraud and abuse detection. Rather than relying on identity verification at account creation, Incandor constructs a behavioral map of every user on a platform from how they physically interact with an app or website — mouse dynamics, keystroke timing, scroll patterns, and on mobile how a device is held. It requires no fraud labels and no enrollment period, working from the first session. At the individual level it identifies account takeovers with greater than 99 percent accuracy; at the population level it separates out coordinated fraud rings, mule operators, shared operators, bots and agents, and coerced or duress sessions. Incandor is delivered as a programmable API and a client-side telemetry SDK rather than a black-box risk score, letting fraud teams combine behavioral signals with their own transaction history, customer records, and business rules. It
  collects only behavioral signals — not what users type, read, or view — keeping user data private by design. The company was founded by Matthew Yekell (CEO) and Luc Rosenzweig (CTO), both Stanford CS graduates. This profile is maintained by the API Evangelist network; the developer platform is currently early access.
image: https://www.incandor.com/logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.incandor.com over HTTP; 3 tools listed.
  name: Incandor MCP Server
  slug: incandor
modified: '2026-07-19'
name: Incandor
nav: Providers
network: true
overview: 'Incandor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fraud Prevention, Behavioral Biometrics, Account Takeover, and Security.


  Incandor''s developer surface includes support and 3 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.39
      facet: regulatory
      mean: 17.9
      score: 2.0
      weight: 0.15
    base: 6.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.35
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 51.7
    operational_transparency: 4.8
  previous_composite: 4.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 2.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/incandor/incandor-2026-07-25T222229.png
security:
- kind: domain-security
  name: Incandor Domain Security
  slug: incandor-domain-security
  summary_line: TLSv1.3 · DMARC
slug: incandor
tags:
- Company
- Fraud Prevention
- Behavioral Biometrics
- Account Takeover
- Security
- Fintech
- Machine Learning
website: https://www.incandor.com
---
