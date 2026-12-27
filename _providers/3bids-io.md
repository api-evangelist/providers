---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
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
    mcp_server: documented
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote streamable-HTTP Model Context Protocol server for 3Bids contractor operations: CRM, jobs, dispatch, estimates and bids, invoicing, calls, messages and reports, scoped by role and permission. Au'
  name: 3Bids Contractor MCP
  slug: 3bids-contractor-mcp
artifact_total: 7
common:
- group: docs
  title: ''
  type: Documentation
  url: https://dev.3bids.io/
- group: auth
  href: https://artifacts.apis.io/3bids-io/authentication/3bids-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/3bids-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/3bids-io/scopes/3bids-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/3bids-io-scopes.yml
- group: agent
  href: https://artifacts.apis.io/3bids-io/llms/3bids-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/3bids-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/3bids-io/well-known/3bids-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/3bids-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/3bids-io/hosts/3bids-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/3bids-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/3bids-io/integrations/3bids-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/3bids-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/3bids-io/vendors/3bids-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/3bids-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/3bids-io/packages/3bids-io-packages.yml
  title: ''
  type: SDKs
  url: packages/3bids-io-packages.yml
- group: build
  href: https://artifacts.apis.io/3bids-io/packages/3bids-io-packages.yml
  title: ''
  type: Packages
  url: packages/3bids-io-packages.yml
- group: company
  title: ''
  type: Website
  url: https://www.3bids.io/
- group: auth
  href: https://artifacts.apis.io/3bids-io/security/3bids-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/3bids-io-domain-security.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.3bids.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.3bids.io/terms
- group: start
  title: ''
  type: Login
  url: https://app.3bids.io/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.3bids.io/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.3bids.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://www.3bids.io/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.3bids.io/privacy
created: '2026-12-24'
description: '3Bids (3Bids Home Services Corp.) builds contractor operating-system software for home and commercial service companies: phone room and AI call answering, CRM and lead pipeline, estimates and e-signed proposals, scheduling and dispatch, a mobile field app, invoicing and payments, memberships and automations, and reporting. It exposes a native, OAuth-protected remote Model Context Protocol (MCP) server so Claude, Codex and other approved AI clients can run contractor workflows against live company data, plus a first-party npm MCP package for demos, affiliate and trusted local use.'
image: https://www.3bids.io/branding/logo.png
layout: provider
mcp_servers:
- description: 'Contractor operations on 3Bids: CRM, jobs, dispatch, estimates, invoicing, calls, and reports.'
  name: 3Bids Contractor MCP
  slug: 3bids-contractor
modified: '2026-12-24'
name: 3Bids
nav: Providers
network: true
overview: '3Bids is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Contractors, Home Services, Field Service Management, and CRM.


  3Bids'' developer surface includes documentation, authentication, and 17 more developer resources.'
plans:
- name: 3Bids Plans Pricing
  plan_count: 0
  slug: 3bids-io-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: 3Bids Rate Limits
  slug: 3bids-io-rate-limits
scopes:
- name: 3Bids Scopes
  scope_count: 6
  slug: 3bids-io-scopes
  summary_line: 6 scopes
score:
  band: emerging
  composite: 22.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.79
      facet: regulatory
      mean: 15.1
      score: 40.4
      weight: 0.15
    base: 18.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.42
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: 3Bids Authentication
  slug: 3bids-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: 3Bids Domain Security
  slug: 3bids-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: 3bids-io
tags:
- Company
- Contractors
- Home Services
- Field Service Management
- CRM
- Dispatch
- MCP
website: https://www.3bids.io/
---
