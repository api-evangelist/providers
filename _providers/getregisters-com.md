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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/getregisters-com/llms/getregisters-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getregisters-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/getregisters-com/well-known/getregisters-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getregisters-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getregisters-com/hosts/getregisters-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getregisters-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getregisters-com/vendors/getregisters-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getregisters-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://getregisters.com/status
- group: start
  title: ''
  type: SignUp
  url: https://getregisters.com/signup?lang=en
- group: commercial
  title: ''
  type: Pricing
  url: https://getregisters.com/pricing
- group: auth
  href: https://artifacts.apis.io/getregisters-com/security/getregisters-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getregisters-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getregisters.com/
coverage:
  checked: '2026-11-10'
  detail: All attempts to fetch OpenAPI files returned 404; no spec discovered on any host.
  evidence:
  - status: 0
    url: https://api.getregisters.com/openapi.json
  - status: 0
    url: https://getregisters.com/openapi.json
  - status: 404
    url: https://assistedliving.getregisters.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: 'getregisters-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-11-10'
name: Get Registers
nav: Providers
network: true
overview: 'Get Registers is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Licensing, Childcare, Packaging, Dental, and Home Care.


  Get Registers'' developer surface includes signup flow, pricing, and 7 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 9.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.87
  coverage:
    artifact_dirs: 8
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 42.9
    operational_transparency: 14.3
  previous_composite: 8.9
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/getregisters-com/getregisters-com-2026-12-08T212150.png
security:
- kind: domain-security
  name: Get Registers Domain Security
  slug: getregisters-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getregisters-com
tags:
- Licensing
- Childcare
- Packaging
- Dental
- Home Care
website: https://getregisters.com/
---
