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
api_count: 1
apis:
- description: API reference for Western Sky Heating & Cooling services.
  name: Western Sky HVAC API
  slug: western-sky-hvac-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/westernskyhvac-com/llms/westernskyhvac-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/westernskyhvac-com-llms.txt
- group: other
  href: https://artifacts.apis.io/westernskyhvac-com/hosts/westernskyhvac-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/westernskyhvac-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/westernskyhvac-com/vendors/westernskyhvac-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/westernskyhvac-com-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.westernskyhvac.com/about/team
- group: company
  title: ''
  type: Blog
  url: https://www.westernskyhvac.com/blog
- group: auth
  href: https://artifacts.apis.io/westernskyhvac-com/security/westernskyhvac-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/westernskyhvac-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.westernskyhvac.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.westernskyhvac.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.westernskyhvac.com/terms
coverage:
  checked: '2026-11-28'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://www.westernskyhvac.com/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-28'
description: Western Sky Heating & Cooling provides residential and commercial heating, cooling, and indoor air quality services across the Flathead and Gallatin Valleys in Montana. Their team of NATE‑certified technicians offers installation, repair, maintenance plans, and financing options, emphasizing licensed, bonded, and insured work. They serve communities including Columbia Falls, Kalispell, Bozeman, and surrounding areas, focusing on reliable, transparent service and customer satisfaction.
image: https://www.westernskyhvac.com/opengraph-image.jpg?opengraph-image.0.vz076-itlvd.jpg?dpl=dpl_3gBkvPhjsuqC88yAPhgVuWrMXw4H
layout: provider
modified: '2026-11-28'
name: Western Sky Heating & Cooling
nav: Providers
network: true
overview: 'Western Sky Heating & Cooling is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include HVAC, Heating, Cooling, Indoor Air Quality, and Montana.


  Western Sky Heating & Cooling''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 10.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.81
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Western Sky Heating & Cooling Domain Security
  slug: westernskyhvac-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: westernskyhvac-com
tags:
- HVAC
- Heating
- Cooling
- Indoor Air Quality
- Montana
- Residential Services
- Commercial Services
website: https://www.westernskyhvac.com/
---
