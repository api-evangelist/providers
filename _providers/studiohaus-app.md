---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
- description: API for Studiohaus platform, documented at the client portal guide.
  name: Studiohaus API
  slug: studiohaus-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/studiohaus-app/plans/studiohaus-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/studiohaus-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/studiohaus-app/llms/studiohaus-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/studiohaus-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/studiohaus-app/well-known/studiohaus-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/studiohaus-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/studiohaus-app/hosts/studiohaus-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/studiohaus-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/studiohaus-app/vendors/studiohaus-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/studiohaus-app-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://platform.studiohaus.app/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://studiohaus.app/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://studiohaus.app/press
- group: start
  title: ''
  type: GettingStarted
  url: https://help.studiohaus.app/getting-started/getting-started-with-studiohaus
- group: docs
  title: ''
  type: Documentation
  url: https://help.studiohaus.app/
- group: auth
  href: https://artifacts.apis.io/studiohaus-app/security/studiohaus-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/studiohaus-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://studiohaus.app/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://studiohaus.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://studiohaus.app/terms
- group: operate
  title: ''
  type: Support
  url: https://studiohaus.app/support
coverage:
  checked: '2026-11-26'
  detail: Documentation is publicly available but no OpenAPI/GraphQL/AsyncAPI spec is published.
  evidence:
  - status: 200
    url: https://studiohaus.app/guides/client-portal
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: Studiohaus provides a practice‑management CRM tailored for interior design studios. It offers a branded client portal for design approvals, integrated invoicing that syncs with QuickBooks, project financial tracking, mileage logging, and a read‑only MCP server for AI assistants. Founded to solve the specific workflow needs of interior designers, the platform streamlines client communication, billing, and project management in one place.
image: https://studiohaus.app/opengraph-image?df38bc135e43307c
layout: provider
modified: '2026-11-25'
name: Studiohaus
nav: Providers
network: true
overview: 'Studiohaus is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, CRM, Interior Design, Practice Management, and Software-as-a-Service.


  Studiohaus'' developer surface includes signup flow, pricing, getting-started guide, documentation, support, and 10 more developer resources.'
plans:
- name: Studiohaus Plans Pricing
  plan_count: 1
  slug: studiohaus-app-plans-pricing
random_paper: 23
score:
  band: emerging
  composite: 22.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 22.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.39
  coverage:
    artifact_dirs: 9
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 22.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Studiohaus Domain Security
  slug: studiohaus-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: studiohaus-app
tags:
- Company
- CRM
- Interior Design
- Practice Management
- Software-as-a-Service
website: https://studiohaus.app/
---
