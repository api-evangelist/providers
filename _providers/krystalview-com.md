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
api_count: 1
apis:
- description: Analytics and measurement API documented at the MCP docs page.
  name: KrystalView API
  slug: api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/krystalview-com/authentication/krystalview-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/krystalview-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/krystalview-com/conformance/krystalview-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/krystalview-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/krystalview-com/well-known/krystalview-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/krystalview-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/krystalview-com/hosts/krystalview-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/krystalview-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/krystalview-com/security/krystalview-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/krystalview-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://krystalview.com/
- group: docs
  title: ''
  type: Documentation
  url: https://krystalview.com/docs/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://krystalview.com/console/signup?plan=shard
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/KrystalView/krystalview-mcp
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://krystalview.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://krystalview.com/console/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://krystalview.com/terms
coverage:
  checked: '2026-11-14'
  detail: No OpenAPI, AsyncAPI, GraphQL, or MCP spec found on api.krystalview.com despite probing common spec endpoints.
  evidence:
  - status: timeout
    url: https://api.krystalview.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-14'
description: KrystalView provides analytics and measurement services for web and mobile applications, offering real‑time data collection, dashboards, and integrations. The platform helps developers understand user behavior, monitor performance, and improve product decisions through detailed event tracking and reporting.
image: https://krystalview.com/img/hero-crystal-v2.png
layout: provider
modified: '2026-11-14'
name: KrystalView
nav: Providers
network: true
overview: 'KrystalView is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Analytics, Web, Mobile, and Data.


  KrystalView''s developer surface includes authentication, documentation, getting-started guide, support, and 8 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 20.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    base: 19.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.39
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.4
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/krystalview-com/krystalview-com-2026-12-08T223511.png
security:
- kind: authentication
  name: KrystalView Authentication
  slug: krystalview-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: KrystalView Domain Security
  slug: krystalview-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: krystalview-com
tags:
- Company
- Analytics
- Web
- Mobile
- Data
website: https://krystalview.com/
---
