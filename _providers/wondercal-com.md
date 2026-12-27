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
- description: API for WonderCal scheduling platform
  name: WonderCal API
  slug: wondercal-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/wondercal-com/llms/wondercal-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wondercal-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/wondercal-com/well-known/wondercal-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wondercal-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/wondercal-com/hosts/wondercal-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wondercal-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/wondercal-com/vendors/wondercal-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wondercal-com-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.wondercal.com/
- group: auth
  href: https://artifacts.apis.io/wondercal-com/security/wondercal-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wondercal-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wondercal.com/
- group: docs
  title: ''
  type: Documentation
  url: https://wondercal.com/#pricing
- group: commercial
  title: ''
  type: Pricing
  url: https://wondercal.com/#pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wondercal.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wondercal.com/privacy
coverage:
  checked: '2026-11-29'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec found on any discovered host.
  evidence:
  - status: 404
    url: https://api.wondercal.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: WonderCal is an AI‑powered scheduling platform that helps groups find optimal meeting times across Google Calendar, Microsoft Outlook, and Apple Calendar. It offers a free 14‑day trial, integrates securely with users’ calendars without exposing private details, and automates invitation sending. The service targets businesses seeking efficient coordination of multi‑person meetings.
image: https://wondercal.com/opengraph-image?9714399fc92305b8
layout: provider
modified: '2026-11-28'
name: WonderCal
nav: Providers
network: true
overview: 'WonderCal is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Scheduling, Artificial Intelligence, Meetings, and Calendar Integration.


  WonderCal''s developer surface includes engineering blog, documentation, pricing, and 8 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 12.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.79
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: WonderCal Domain Security
  slug: wondercal-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: wondercal-com
tags:
- Company
- Scheduling
- Artificial Intelligence
- Meetings
- Calendar Integration
- Software-as-a-Service
website: https://wondercal.com/
---
