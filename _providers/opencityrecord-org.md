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
- description: API for OpenCityRecord providing civic data access as described in the developer portal.
  name: OpenCityRecord API
  slug: opencityrecord-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/opencityrecord-org/hosts/opencityrecord-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/opencityrecord-org-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://opencityrecord.org/terms
- group: operate
  title: ''
  type: Support
  url: https://opencityrecord.org/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://opencityrecord.org/privacy
- group: start
  title: ''
  type: Login
  url: https://opencityrecord.org/mcp/login
- group: docs
  title: ''
  type: Documentation
  url: https://opencityrecord.org/guides/follow-your-city-council
- group: start
  title: ''
  type: DeveloperPortal
  url: https://opencityrecord.org/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://opencityrecord.org/mcp
- group: auth
  href: https://artifacts.apis.io/opencityrecord-org/security/opencityrecord-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opencityrecord-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://opencityrecord.org/
coverage:
  checked: '2026-11-20'
  detail: Developer portal provides HTML docs but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://opencityrecord.org/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: 'opencityrecord-org is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-11-19'
name: opencityrecord-org
nav: Providers
network: true
overview: 'opencityrecord-org is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  opencityrecord-org''s developer surface includes support, documentation, getting-started guide, and 7 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 16.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.1
  coverage:
    artifact_dirs: 5
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 35.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: opencityrecord-org Domain Security
  slug: opencityrecord-org-domain-security
  summary_line: TLSv1.3 · DMARC
slug: opencityrecord-org
tags:
- Company
website: https://opencityrecord.org/
---
