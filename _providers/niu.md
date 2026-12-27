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
    agentic_commerce: platform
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
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for NIU platform accessible via portal.niu.com (requires authentication)
  name: NIU Portal API
  slug: niu-portal-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/niu/llms/niu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/niu-llms.txt
- group: agent
  href: https://artifacts.apis.io/niu/well-known/niu-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/niu-well-known.yml
- group: other
  href: https://artifacts.apis.io/niu/hosts/niu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/niu-hosts.yml
- group: other
  href: https://artifacts.apis.io/niu/vendors/niu-vendors.yml
  title: ''
  type: Vendors
  url: vendors/niu-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://global.niu.com/press
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.niu.com/
- group: auth
  href: https://artifacts.apis.io/niu/security/niu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/niu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://niu.com/
- group: company
  title: ''
  type: Blog
  url: https://global.niu.com/en-us/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://global.niu.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://global.niu.com/contact
- group: other
  href: https://artifacts.apis.io/niu/privacy/niu-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/niu-privacy-policy.yml
coverage:
  checked: '2026-10-28'
  detail: API endpoints require authentication and redirect to a login page (302 response)
  evidence:
  - status: 302
    url: https://portal.niu.com/api/v1/customers
  reason: partner-login
  state: gated
created: '2026-10-28'
description: NIU is a global brand focused on urban electric mobility, designing, manufacturing and selling smart electric scooters, e‑bikes and related accessories. The company emphasizes technology, style and sustainability, offering a portfolio that includes the NQi, MQi, UQi, RQi, XQi, BQi and KQi series. NIU operates a worldwide dealer network, provides warranty and service support, and maintains a consumer‑focused app for vehicle monitoring and anti‑theft features. Its products target commuters, campus users and recreational riders, aiming to make electric transportation accessible and enjoyable.
image: https://global.niu.com/assets/icons/icon_512x512.png
layout: provider
modified: '2026-10-28'
name: NIU
nav: Providers
network: true
overview: 'NIU is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Electric Vehicles, Scooters, E-Bikes, Mobility, and Technology.


  NIU''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 13.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.11
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 12.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/niu/niu-2026-11-03T140236.png
security:
- kind: domain-security
  name: NIU Domain Security
  slug: niu-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: niu
tags:
- Electric Vehicles
- Scooters
- E-Bikes
- Mobility
- Technology
- Company
website: https://niu.com/
---
