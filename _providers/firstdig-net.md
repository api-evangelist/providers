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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API providing access to building permit data as documented in the Guides.
  name: FirstDig API
  slug: firstdig-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/firstdig-net/llms/firstdig-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/firstdig-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/firstdig-net/well-known/firstdig-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/firstdig-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/firstdig-net/hosts/firstdig-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/firstdig-net-hosts.yml
- group: auth
  href: https://artifacts.apis.io/firstdig-net/security/firstdig-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/firstdig-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://firstdig.net/
- group: docs
  title: ''
  type: Documentation
  url: https://firstdig.net/docs
- group: docs
  title: ''
  type: APIReference
  url: https://firstdig.net/api
- group: start
  title: ''
  type: GettingStarted
  url: https://firstdig.net/signup
- group: operate
  title: ''
  type: Support
  url: https://firstdig.net/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://firstdig.net/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://firstdig.net/privacy
coverage:
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite public documentation.
  evidence:
  - status: 404
    url: https://api.firstdig.net/openapi.json
  - status: 404
    url: https://api.firstdig.net/openapi.yaml
  - status: 404
    url: https://api.firstdig.net/v1/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: FirstDig provides daily email alerts of newly issued building permits across U.S. cities, helping contractors and service businesses stay ahead of opportunities. By aggregating open-data from municipal portals, the platform checks permits hourly and categorizes them into 18 trades, including roofing, solar, HVAC, pools, and more. Users receive a concise morning summary tailored to their service area, enabling timely outreach and project planning. The service offers a 14‑day free trial and aims to streamline lead generation for local businesses.
image: https://firstdig.net/og.png?v=2
layout: provider
modified: '2026-11-08'
name: FirstDig
nav: Providers
network: true
overview: 'FirstDig is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Building Permits, Contractors, Real Estate, Data Aggregation, and Email Alerts.


  FirstDig''s developer surface includes documentation, API reference, getting-started guide, support, and 7 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    base: 11.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.02
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 11.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/firstdig-net/firstdig-net-2026-12-08T205848.png
security:
- kind: domain-security
  name: FirstDig Domain Security
  slug: firstdig-net-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: firstdig-net
tags:
- Building Permits
- Contractors
- Real Estate
- Data Aggregation
- Email Alerts
website: https://firstdig.net/
---
