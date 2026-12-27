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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/bluwaveai/hosts/bluwaveai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bluwaveai-hosts.yml
- group: other
  href: https://artifacts.apis.io/bluwaveai/vendors/bluwaveai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bluwaveai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bluwave-ai.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://help.bluwave-ai.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.bluwave-ai.com/news
- group: other
  title: ''
  type: Leadership
  url: https://www.bluwave-ai.com/team
- group: company
  title: ''
  type: Blog
  url: https://www.bluwave-ai.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://help.bluwave-ai.com/
- group: auth
  href: https://artifacts.apis.io/bluwaveai/security/bluwaveai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bluwaveai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bluwave-ai.com
- group: commercial
  href: https://artifacts.apis.io/bluwaveai/terms/bluwaveai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bluwaveai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bluwaveai/privacy/bluwaveai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bluwaveai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bluwaveai/eligibility/bluwaveai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bluwaveai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/bluwaveai/data-license/bluwaveai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bluwaveai-data-license.yml
coverage:
  checked: '2026-09-29'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found on the API or docs hosts.
  evidence:
  - status: 404
    url: https://help.bluwave-ai.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-29'
description: BluWave-ai, founded in Ottawa, Canada in 2017, provides artificial intelligence SaaS platforms that help utilities, data centers, independent power producers, enterprises and fleet operators optimize renewable energy, storage and electric transportation assets, accelerating the global energy transition and reducing emissions.
image: https://img.pagecloud.com/ohHXppVgpSV4xIYSQVNEB_AJHj8=/1300x0/filters:no_upscale()/bluwave-ai/Wind_turbines_California_Photo_by_Cameron_Venti_on_Unsplash_med-q178f.jpg
layout: provider
modified: '2026-09-29'
name: Bluwaveai
nav: Providers
network: true
overview: 'Bluwaveai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Clean Energy, Smart Grid, Energy Storage, and Data Center.


  Bluwaveai''s developer surface includes engineering blog, documentation, and 12 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.7
      facet: regulatory
      mean: 13.2
      score: 8.5
      weight: 0.15
    base: 13.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.76
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 12.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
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
  name: Bluwaveai Domain Security
  slug: bluwaveai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bluwaveai
tags:
- Artificial Intelligence
- Clean Energy
- Smart Grid
- Energy Storage
- Data Center
- Electric Vehicles
- Utilities
website: https://www.bluwave-ai.com
---
