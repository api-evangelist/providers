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
- description: Camberstack provides a suite of marketing tools accessible via its developer portal.
  name: Camberstack API
  slug: camberstack-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/camberstack-io/hosts/camberstack-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/camberstack-io-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://camberstack.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://camberstack.io/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://camberstack.io/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://camberstack.io/#setup
- group: docs
  title: ''
  type: Documentation
  url: https://dev.camberstack.io/
- group: auth
  href: https://artifacts.apis.io/camberstack-io/security/camberstack-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/camberstack-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://camberstack.io/
- group: commercial
  href: https://artifacts.apis.io/camberstack-io/terms/camberstack-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/camberstack-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/camberstack-io/privacy/camberstack-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/camberstack-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/camberstack-io/eligibility/camberstack-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/camberstack-io-eligibility.yml
coverage:
  checked: '2026-11-04'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable spec found on any discovered host.
  evidence:
  - status: no-response
    url: https://api.camberstack.io/openapi.json
  - status: no-response
    url: https://dev.camberstack.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-04'
description: 'camberstack-io is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://camberstack.io/logo.png
layout: provider
modified: '2026-11-04'
name: camberstack-io
nav: Providers
network: true
overview: 'camberstack-io is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  camberstack-io''s developer surface includes changelog, getting-started guide, documentation, and 8 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 15.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.07
  coverage:
    artifact_dirs: 10
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 15.1
    discoverability: 46.4
    operational_transparency: 14.3
  previous_composite: 14.1
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/camberstack-io/camberstack-io-2026-12-08T195241.png
security:
- kind: domain-security
  name: camberstack-io Domain Security
  slug: camberstack-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: camberstack-io
tags:
- Company
website: https://camberstack.io/
---
