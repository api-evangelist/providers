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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation for Cencurity, covering proxy architecture and streaming security.
  name: Cencurity API
  slug: cencurity-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/cencurity/authentication/cencurity-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cencurity-authentication.yml
- group: other
  href: https://artifacts.apis.io/cencurity/hosts/cencurity-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cencurity-hosts.yml
- group: other
  href: https://artifacts.apis.io/cencurity/vendors/cencurity-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cencurity-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cencurity.com/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cencurity
- group: docs
  title: ''
  type: Documentation
  url: https://cencurity.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://cencurity.com/docs/getting-started/quickstart
- group: auth
  href: https://artifacts.apis.io/cencurity/security/cencurity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cencurity-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cencurity.com/
- group: commercial
  href: https://artifacts.apis.io/cencurity/terms/cencurity-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cencurity-terms-of-service.yml
coverage:
  checked: '2026-10-16'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite probing common spec URLs on both the website and API host.
  evidence:
  - status: 404
    url: https://cencurity.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-16'
description: Cencurity provides a security gateway for LLM agents that detects and blocks prompt leakage, secrets, PII, and risky output in real time. It offers centralized dashboards, end‑to‑end log analysis, policy‑first detection, automatic redaction, and audit‑ready reporting. The service integrates with any LLM and IDE and is built for developers who need governed AI coding without disrupting workflows.
layout: provider
modified: '2026-10-16'
name: Cencurity
nav: Providers
network: true
overview: 'Cencurity is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Security, LLM Proxy, Real-time Threat Monitoring, Audit Reporting, and Developer Tools.


  Cencurity''s developer surface includes authentication, documentation, getting-started guide, and 7 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 15.1
      score: 11.5
      weight: 0.15
    base: 15.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.52
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 53.6
    operational_transparency: 4.8
  previous_composite: 14.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cencurity/cencurity-2026-11-03T123635.png
security:
- kind: authentication
  name: Cencurity Authentication
  slug: cencurity-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Cencurity Domain Security
  slug: cencurity-domain-security
  summary_line: TLSv1.3 · HSTS
slug: cencurity
tags:
- AI Security
- LLM Proxy
- Real-time Threat Monitoring
- Audit Reporting
- Developer Tools
- Policy Enforcement
website: https://cencurity.com/
---
