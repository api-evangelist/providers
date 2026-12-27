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
api_count: 1
apis:
- description: API for Meetelise's AI-powered leasing platform, as documented on the public website.
  name: Meetelise API
  slug: meetelise-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/meetelise/well-known/meetelise-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/meetelise-well-known.yml
- group: other
  href: https://artifacts.apis.io/meetelise/hosts/meetelise-hosts.yml
  title: ''
  type: Hosts
  url: hosts/meetelise-hosts.yml
- group: other
  href: https://artifacts.apis.io/meetelise/vendors/meetelise-vendors.yml
  title: ''
  type: Vendors
  url: vendors/meetelise-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.meetelise.com/hc
- group: start
  title: ''
  type: Login
  url: https://login.meetelise.com/u/login/identifier?state=hKFo2SB4Q3dRTUVZSlVISGhKX3JISjNHLXRCNmFsMU90M3daMqFur3VuaXZlcnNhbC1sb2dpbqN0aWTZIHJ6MDUzRjB6V2ZraVZPc2xBb3pRUWVzcG45MUlRZXpTo2NpZNkgQ29rTEpuWkxKWUlyOU9tWW43a1hMN0lOeXJ6UUF5Wlc
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MeetElise
- group: auth
  href: https://artifacts.apis.io/meetelise/security/meetelise-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meetelise-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.meetelise.com
coverage:
  checked: '2026-12-16'
  detail: Public docs exist but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on owned hosts.
  evidence:
  - status: 200
    url: https://raw.githubusercontent.com/MeetElise/docs/main/api-reference/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-15'
description: Meetelise provides AI-powered leasing and property management solutions for multifamily real‑estate operators. Their platform, EliseAI, automates lead handling, tour scheduling, voice calls, chat, payments, and CRM integration, helping teams respond to prospects within minutes and streamline resident services. The company markets its suite through a web portal that showcases product features, customer stories, and a blog about AI in leasing.
image: https://cdn.prod.website-files.com/639b846a8a927f77dd530f03/646bdfb355c517a6e3db99e9_Hero%20(2).jpg
layout: provider
modified: '2026-12-15'
name: Meetelise
nav: Providers
network: true
overview: 'Meetelise is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Real Estate, Property Management, Leasing Automation, and Software-as-a-Service.


  Meetelise''s developer surface includes support and 7 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 9.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.3
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 57.1
    operational_transparency: 4.8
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Meetelise Domain Security
  slug: meetelise-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: meetelise
tags:
- Artificial Intelligence
- Real Estate
- Property Management
- Leasing Automation
- Software-as-a-Service
website: https://www.meetelise.com
---
