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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/sponteous/hosts/sponteous-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sponteous-hosts.yml
- group: other
  href: https://artifacts.apis.io/sponteous/vendors/sponteous-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sponteous-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.sponteous.com/login
- group: auth
  href: https://artifacts.apis.io/sponteous/security/sponteous-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sponteous-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sponteous.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.sponteous.com/demo
- group: operate
  title: ''
  type: Support
  url: https://www.sponteous.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.sponteous.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sponteous.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sponteous.com/privacy-policy
coverage:
  checked: '2026-11-17'
  detail: The provider's website offers only HTML pages with no publicly available OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://www.sponteous.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: Sponteous provides a pre‑arrival upselling platform for hotels, enabling guests to bid on premium rooms and purchase additional products before check‑in. The solution automates personalized invitations via email, SMS, or WhatsApp, integrates with major PMS and booking systems, and offers a demo and pricing information on its site.
image: https://cdn.prod.website-files.com/64b6f4c9fd92028bb79339b9/64c1f770914204c638a396c0_sponteous-cover-2400x1260.png
layout: provider
modified: '2026-11-16'
name: Sponteous
nav: Providers
network: true
overview: 'Sponteous is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hospitality, Upselling, Software-as-a-Service, and Guest Experience.


  Sponteous'' developer surface includes getting-started guide, support, engineering blog, pricing, and 6 more developer resources.'
plans:
- name: Sponteous Plans Pricing
  plan_count: 0
  slug: sponteous-plans-pricing
random_paper: 8
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 14.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.87
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 12.9
  provenance:
    mcp: unknown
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
security:
- kind: domain-security
  name: Sponteous Domain Security
  slug: sponteous-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sponteous
tags:
- Company
- Hospitality
- Upselling
- Software-as-a-Service
- Guest Experience
website: https://www.sponteous.com/
---
