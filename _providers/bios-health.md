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
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/bios-health/llms/bios-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bios-health-llms.txt
- group: agent
  href: https://artifacts.apis.io/bios-health/well-known/bios-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bios-health-well-known.yml
- group: other
  href: https://artifacts.apis.io/bios-health/hosts/bios-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bios-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/bios-health/vendors/bios-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bios-health-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bios.health/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.bios.health/news
- group: company
  title: ''
  type: Blog
  url: https://www.bios.health/blog
- group: auth
  href: https://artifacts.apis.io/bios-health/security/bios-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bios-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bios.health
coverage:
  checked: '2026-12-11'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found at the provider's API host.
  evidence:
  - status: 0
    url: https://api.bios.health/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-10'
description: BIOS Health is unlocking the potential of the nervous system in treating chronic disease by using AI-powered neural interfaces that can automatically read and write neural signals. Beginning with cardiac conditions, BIOS envisions a new field of digital health treatments that use this new data-driven insight from the nervous system to create personalised, precision medicine.
image: https://static.wixstatic.com/media/282fa6_930d780ad3ed4e5d8b5429c9add8399b~mv2.jpg/v1/fill/w_2046,h_1210,al_c/282fa6_930d780ad3ed4e5d8b5429c9add8399b~mv2.jpg
layout: provider
modified: '2026-12-10'
name: BIOS Health
nav: Providers
network: true
overview: 'BIOS Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Neural Engineering, Artificial Intelligence, Digital Health, and Precision Medicine.


  BIOS Health''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 6.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 12.1
      score: 3.7
      weight: 0.15
    base: 7.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.61
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 6.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BIOS Health Domain Security
  slug: bios-health-domain-security
  summary_line: TLSv1.3 · HSTS
slug: bios-health
tags:
- Company
- Neural Engineering
- Artificial Intelligence
- Digital Health
- Precision Medicine
website: https://www.bios.health
---
