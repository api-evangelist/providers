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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/encina/llms/encina-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/encina-llms.txt
- group: agent
  href: https://artifacts.apis.io/encina/well-known/encina-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/encina-well-known.yml
- group: other
  href: https://artifacts.apis.io/encina/hosts/encina-hosts.yml
  title: ''
  type: Hosts
  url: hosts/encina-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.encina.com/terms-and-conditions/
- group: operate
  title: ''
  type: Support
  url: https://www.encina.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.encina.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.encina.com/press/
- group: other
  title: ''
  type: Leadership
  url: https://www.encina.com/leadership/
- group: auth
  href: https://artifacts.apis.io/encina/security/encina-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/encina-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.encina.com/
coverage:
  checked: '2026-12-01'
  detail: No public API documentation or machine-readable contract was found on the provider's hosts.
  evidence:
  - status: 0
    url: https://api.encina.com/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-12-01'
description: Encina is a technology company focused on providing innovative solutions in the renewable energy sector. The firm offers a suite of APIs that enable integration with its energy management platforms, data analytics services, and device monitoring tools. While detailed public documentation is limited, Encina aims to support developers in building applications that leverage real-time energy data, optimize resource usage, and facilitate sustainable operations across various industries.
image: https://www.encina.com/wp-content/uploads/2026/01/Screenshot-2026-01-21-at-9.36.26-AM-1024x583.png
layout: provider
modified: '2026-12-01'
name: Encina
nav: Providers
network: true
overview: 'Encina is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Renewable Energy, Sustainability, and Technology.


  Encina''s developer surface includes support and 9 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 13.2
      score: 12.8
      weight: 0.15
    base: 9.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.28
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 9.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 12.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Encina Domain Security
  slug: encina-domain-security
  summary_line: TLSv1.3 · HSTS
slug: encina
tags:
- Company
- Renewable Energy
- Sustainability
- Technology
website: https://www.encina.com/
---
