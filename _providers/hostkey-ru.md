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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    operation_distinctiveness: distinct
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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://invapi.hostkey.ru
  baseurl_source: declared
  description: 'HOSTKEY API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-11); not the provider''s own document.'
  name: HOSTKEY API
  slug: hostkey-ru-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/hostkey-ru/rules/hostkey-ru-rules.yml
  title: ''
  type: Spectral
  url: rules/hostkey-ru-rules.yml
- group: design
  href: https://artifacts.apis.io/hostkey-ru/vocabulary/hostkey-ru-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hostkey-ru-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/hostkey-ru/authentication/hostkey-ru-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hostkey-ru-authentication.yml
- group: design
  href: https://artifacts.apis.io/hostkey-ru/conformance/hostkey-ru-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hostkey-ru-conformance.yml
- group: other
  href: https://artifacts.apis.io/hostkey-ru/hosts/hostkey-ru-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hostkey-ru-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hostkey.ru/services/s3-object-storage/terms-and-conditions-of-plan-transition/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hostkey.ru/
- group: auth
  title: ''
  type: Security
  url: https://hostkey.ru/apps/security/
- group: commercial
  title: ''
  type: Pricing
  url: https://hostkey.ru/apps/managed-apps/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://hostkey.ru/news/
- group: start
  title: ''
  type: Login
  url: https://hostkey.ru/login/
- group: docs
  title: ''
  type: Documentation
  url: https://hostkey.ru/documentation/
- group: company
  title: ''
  type: Blog
  url: https://hostkey.ru/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://hostkey.ru/documentation/apidocs/
- group: auth
  href: https://artifacts.apis.io/hostkey-ru/security/hostkey-ru-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hostkey-ru-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hostkey.ru/
coverage:
  checked: '2026-11-11'
  detail: Documentation pages exist but no machine‑readable OpenAPI/GraphQL/AsyncAPI spec is published.
  evidence:
  - status: 200
    url: https://hostkey.ru/documentation/apidocs/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-11'
description: HOSTKEY provides server rental services in Tier III data centers across Europe, the USA, and Russia, along with private cloud design, deployment, and support. They serve corporate and individual clients, offering dedicated servers, VPS/VDS, GPU servers, S3‑compatible object storage, and networking equipment. The company emphasizes high availability, low latency, and scalable infrastructure, with options for custom software stacks and AI‑optimized hardware.
layout: provider
modified: '2026-11-11'
name: HOSTKEY
nav: Providers
network: true
overview: 'HOSTKEY is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Hosting, Cloud, Servers, Dedicated, and VPS.


  The HOSTKEY catalog on APIs.io includes 1 Spectral governance ruleset.


  HOSTKEY''s developer surface includes authentication, pricing, documentation, engineering blog, API reference, and 11 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: HOSTKEY API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: hostkey-ru-rules
score:
  band: thin
  composite: 29.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    base: 28.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.91
  coverage:
    artifact_dirs: 15
    catalog_earned: 40.8
    catalog_earned_first_party: 0.0
    catalog_gap: 74.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 35.6
    contract_quality: 13.5
    developer_ergonomics: 30.2
    discoverability: 64.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.9
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: HOSTKEY Authentication
  slug: hostkey-ru-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: HOSTKEY Domain Security
  slug: hostkey-ru-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hostkey-ru
tags:
- Hosting
- Cloud
- Servers
- Dedicated
- VPS
website: https://hostkey.ru/
---
