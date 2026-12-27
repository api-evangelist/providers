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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: start
  title: ''
  type: Sandbox
  url: https://opna.energy/sandbox/tool
- group: other
  href: https://artifacts.apis.io/opna/hosts/opna-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/opna-hosts.yml
- group: docs
  title: ''
  type: Documentation
  url: https://opna.energy/resources
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Opna
- group: auth
  href: https://artifacts.apis.io/opna/security/opna-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opna-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://opna.energy/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://opna.energy/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.opna.earth/terms-and-conditions
- group: company
  title: ''
  type: Blog
  url: https://opna.energy/insights
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://opna.energy/privacy
coverage:
  checked: '2026-12-23'
  detail: Opna (Salt Global Tech Limited) runs a Framer marketing site at opna.energy and a login-backed React app at app.opna.earth, and publishes no developer docs, OpenAPI, llms.txt, SDK or public GitHub repos; the only API-shaped path, app.opna.earth/mcp, answers 403 to anonymous GETs and is not documented anywhere.
  evidence:
  - status: 200
    url: https://opna.energy/
  - status: 403
    url: https://app.opna.earth/mcp
  - status: 404
    url: https://opna.energy/llms.txt
  - status: 200
    url: https://github.com/opna
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Opna (Salt Global Tech Limited, trading as Opna; formerly SALT, a carbon-removal marketplace) is the market infrastructure for critical power equipment such as transformers, switchgear, HV cables and generators. It verifies OEM supply and factory capacity, manages transferable slot reservations, and finances equipment for data centre operators, renewable developers and industry so projects energise faster in the UK and Europe. Opna publishes no public developer API.
image: https://framerusercontent.com/assets/Th5Ynm0lweDajzttwZNRRJe8CsA.png
layout: provider
modified: '2026-12-23'
name: Opna
nav: Providers
network: true
overview: 'Opna is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Data Center, Supply Chain, and Power Infrastructure.


  Opna''s developer surface includes sandbox, documentation, engineering blog, and 7 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.28
      facet: regulatory
      mean: 13.2
      score: 11.3
      weight: 0.15
    base: 12.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.28
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Opna Domain Security
  slug: opna-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: opna
tags:
- Company
- Energy
- Data Center
- Supply Chain
- Power Infrastructure
- Climate
- Marketplace
website: https://opna.energy/
---
