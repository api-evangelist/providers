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
- description: StringSpec provides an MCP interface for its services.
  name: StringSpec API
  slug: stringspec-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/stringspec-com/hosts/stringspec-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stringspec-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/stringspec-com/vendors/stringspec-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stringspec-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stringspec.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stringspec.com/privacy/
- group: auth
  href: https://artifacts.apis.io/stringspec-com/security/stringspec-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stringspec-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stringspec.com/
coverage:
  checked: '2026-11-26'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found despite probing API hosts.
  evidence:
  - status: 404
    url: https://api.stringspec.com/openapi.json
  - status: 404
    url: https://api.stringspec.com/openapi.yaml
  - status: 404
    url: https://api.stringspec.com/swagger.json
  - status: 404
    url: https://api.stringspec.com/v1/openapi.json
  - status: 404
    url: https://api.stringspec.com/api-docs
  - status: 404
    url: https://api.stringspec.com/docs
  - status: 404
    url: https://api.stringspec.com/redoc
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: 'stringspec-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://stringspec.com/assets/og-image.png?v=b7fd56c0
layout: provider
modified: '2026-11-25'
name: stringspec-com
nav: Providers
network: true
overview: stringspec-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 14
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 7.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.51
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 0.0
  previous_composite: 6.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: stringspec-com Domain Security
  slug: stringspec-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stringspec-com
tags:
- Company
website: https://stringspec.com/
---
