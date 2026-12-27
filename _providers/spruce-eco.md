---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Spruce Eco Agentic Access
  operation_count: 3
  slug: spruce-eco-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.spruce.eco
  baseurl_source: declared
  description: Endpoints for obtaining API access tokens.
  name: Spruce Eco Authentication API
  slug: spruce-eco-authentication-api
- baseURL: https://api.spruce.eco
  baseurl_source: declared
  description: Heat loss calculations.
  name: Spruce Eco Estimates API
  slug: spruce-eco-estimates-api
- baseURL: https://api.spruce.eco
  baseurl_source: declared
  description: Job and property management.
  name: Spruce Eco Jobs API
  slug: spruce-eco-jobs-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/spruce-eco/agentic-access/spruce-eco-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spruce-eco-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/spruce-eco/rules/spruce-eco-rules.yml
  title: ''
  type: Spectral
  url: rules/spruce-eco-rules.yml
- group: design
  href: https://artifacts.apis.io/spruce-eco/vocabulary/spruce-eco-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/spruce-eco-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/spruce-eco/errors/spruce-eco-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spruce-eco-problem-types.yml
- group: design
  href: https://artifacts.apis.io/spruce-eco/conformance/spruce-eco-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spruce-eco-conformance.yml
- group: other
  href: https://artifacts.apis.io/spruce-eco/hosts/spruce-eco-hosts.yml
  title: ''
  type: Hosts
  url: hosts/spruce-eco-hosts.yml
- group: auth
  href: https://artifacts.apis.io/spruce-eco/authentication/spruce-eco-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spruce-eco-authentication.yml
- group: auth
  href: https://artifacts.apis.io/spruce-eco/security/spruce-eco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spruce-eco-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spruce.eco
created: '2026-12-14'
description: Spruce Eco provides software for heat pump, solar and battery installers in the UK, enabling them to survey, design and quote installations in one place. The platform handles heat loss calculations, proposal generation and Management of Change (MCS) paperwork, streamlining the workflow for installers and improving accuracy and compliance. Spruce aims to simplify the transition to renewable energy solutions for residential and commercial projects, offering tools for project management, customer communication, and integration with industry standards.
image: https://framerusercontent.com/assets/ORsxipNHg5DVNMDhfVv7AInR934.png
layout: provider
modified: '2026-12-14'
name: Spruce Eco
nav: Providers
network: true
overview: 'Spruce Eco publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Authentication API, Estimates API, and Jobs API. Tagged areas include Company, Heat Pump, Solar, Battery, and Installer.


  The Spruce Eco catalog on APIs.io includes 1 Spectral governance ruleset.


  Spruce Eco''s developer surface includes authentication and 8 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Spruce Eco API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: spruce-eco-rules
score:
  band: emerging
  composite: 24.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.16
      facet: regulatory
      mean: 13.2
      score: 12.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 25.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.8
  coverage:
    artifact_dirs: 15
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 56.4
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 12.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Spruce Eco Authentication
  slug: spruce-eco-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Spruce Eco Domain Security
  slug: spruce-eco-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: spruce-eco
tags:
- Company
- Heat Pump
- Solar
- Battery
- Installer
- Renewable Energy
website: https://spruce.eco
---
