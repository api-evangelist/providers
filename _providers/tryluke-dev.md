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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Stage (operating as Luke) is an open-source Mac application that enables developers to plan features out loud with AI agents.
  name: Luke
  slug: luke
artifact_total: 2
common:
- group: operate
  href: https://artifacts.apis.io/tryluke-dev/changelog/tryluke-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tryluke-dev-changelog.yml
- group: other
  href: https://artifacts.apis.io/tryluke-dev/hosts/tryluke-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tryluke-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/tryluke-dev/vendors/tryluke-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tryluke-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tryluke-dev/security/tryluke-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tryluke-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tryluke.dev/
- group: company
  title: ''
  type: About
  url: https://tryluke.dev/about
- group: operate
  title: ''
  type: Changelog
  url: https://tryluke.dev/changelog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tryluke.dev/privacy
- group: other
  href: https://artifacts.apis.io/tryluke-dev/privacy/tryluke-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tryluke-dev-privacy-policy.yml
coverage:
  checked: '2026-10-29'
  detail: No OpenAPI, AsyncAPI, GraphQL, or gRPC specifications were found on the provider's hosts.
  evidence:
  - status: 404
    url: https://api.tryluke.dev/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: Stage (operating as Luke) is an open-source Mac application that enables developers to plan features out loud with AI agents. The tool reads code while users discuss requirements, then generates detailed implementation plans that can be fed into large language model code assistants. Founded in 2026 and backed by Y Combinator, Stage aims to streamline the software planning process through conversational interaction and automated plan generation.
image: https://tryluke.dev/luke-og-card.png
layout: provider
modified: '2026-10-29'
name: Stage
nav: Providers
network: true
overview: 'Stage is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Planning, Open Source, and Mac App.


  Stage''s developer surface includes changelog and 8 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 10.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.41
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 9.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Stage Domain Security
  slug: tryluke-dev-domain-security
  summary_line: TLSv1.3 · HSTS
slug: tryluke-dev
tags:
- Company
- Artificial Intelligence
- Planning
- Open Source
- Mac App
website: https://tryluke.dev/
---
