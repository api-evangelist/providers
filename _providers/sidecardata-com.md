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
    well_known_catalog: true
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Sidecar Data platform API (no public machine-readable spec discovered).
  name: Sidecar Data API
  slug: sidecar-data-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/sidecardata-com/well-known/sidecardata-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sidecardata-com-well-known.yml
- group: agent
  href: https://artifacts.apis.io/sidecardata-com/llms/sidecardata-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sidecardata-com-llms.txt
- group: other
  href: https://artifacts.apis.io/sidecardata-com/a2a/sidecardata-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/sidecardata-com-a2a.yml
- group: other
  href: https://artifacts.apis.io/sidecardata-com/hosts/sidecardata-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sidecardata-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sidecardata-com/vendors/sidecardata-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sidecardata-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.sidecardata.com/auth/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.sidecardata.com/
- group: auth
  href: https://artifacts.apis.io/sidecardata-com/security/sidecardata-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sidecardata-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sidecardata.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sidecardata.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sidecardata.com/llms.txt
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sidecardata.com/quickstart
- group: company
  title: ''
  type: Blog
  url: https://sidecardata.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sidecardata.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sidecardata.com/tos
coverage:
  checked: '2026-11-24'
  detail: Docs are public but no OpenAPI/AsyncAPI/GraphQL spec could be fetched from any discovered host.
  evidence:
  - status: 0
    url: https://api.sidecardata.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Sidecar Data provides a platform that helps data teams prepare and maintain their data infrastructure for AI readiness. It offers agents that monitor data quality, metadata, context, technical debt, and cost, delivering continuous evaluation and improvement. The service includes tools for data modeling, quality evaluations, and context retrieval, aiming to ensure trustworthy AI outputs and streamlined data platform operations.
image: https://pub-bb2e103a32db4e198524a2e9ed8f35b4.r2.dev/lovp_1h5jamrphx8qtaf95f5ht06s47/bbf94116eecf32594ac645c056cca626_1790773116532.png
layout: provider
modified: '2026-11-24'
name: Sidecar Data
nav: Providers
network: true
overview: 'Sidecar Data is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Platform, AI Readiness, Data Quality, and Metadata.


  Sidecar Data''s developer surface includes documentation, API reference, getting-started guide, engineering blog, and 11 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 19.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.05
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.0
  provenance:
    mcp: unknown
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
  name: Sidecar Data Domain Security
  slug: sidecardata-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sidecardata-com
tags:
- Company
- Data Platform
- AI Readiness
- Data Quality
- Metadata
website: https://sidecardata.com/
---
