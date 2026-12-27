---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Pact Agentic Access
  operation_count: 11
  slug: pact-agentic-access
  summary_line: 11 operations · 4 acting
api_count: 1
apis:
- description: Pact Broker is a hypermedia HAL API for storing and retrieving consumer contracts created with the Pact contract testing framework. It enables teams to share, version, and verify pacts between consume
  name: Pact Broker API
  slug: pact-broker
- baseURL: https://pact-broker.example.com
  baseurl_source: spec
  description: The Index API from Pact — 1 operation(s) for index.
  name: Pact Index API
  slug: pact-index-api
- baseURL: https://pact-broker.example.com
  baseurl_source: spec
  description: The Pacticipants API from Pact — 3 operation(s) for pacticipants.
  name: Pact Pacticipants API
  slug: pact-pacticipants-api
- baseURL: https://pact-broker.example.com
  baseurl_source: spec
  description: The Pacts API from Pact — 2 operation(s) for pacts.
  name: Pact Pacts API
  slug: pact-pacts-api
- baseURL: https://pact-broker.example.com
  baseurl_source: spec
  description: The Verifications API from Pact — 1 operation(s) for verifications.
  name: Pact Verifications API
  slug: pact-verifications-api
- baseURL: https://pact-broker.example.com
  baseurl_source: spec
  description: The Webhooks API from Pact — 1 operation(s) for webhooks.
  name: Pact Webhooks API
  slug: pact-webhooks-api
artifact_total: 19
collections:
- collection_type: open
  name: Pact Broker Index API
  slug: open-pact-index-api
- collection_type: open
  name: Pact Broker Index Pacticipants API
  slug: open-pact-pacticipants-api
- collection_type: open
  name: Pact Broker Index Pacts API
  slug: open-pact-pacts-api
- collection_type: open
  name: Pact Broker Index Verifications API
  slug: open-pact-verifications-api
- collection_type: open
  name: Pact Broker Index Webhooks API
  slug: open-pact-webhooks-api
- collection_type: open
  name: Pact Broker API
  slug: open-pact
common:
- group: commercial
  href: https://artifacts.apis.io/pact/plans/pact-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pact-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pact/rate-limits/pact-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pact-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pact/finops/pact-finops.yml
  title: ''
  type: FinOps
  url: finops/pact-finops.yml
- group: other
  href: https://artifacts.apis.io/pact/capabilities/pact-capability-edges.yml
  title: Pact Business Capability Map
  type: CapabilityMap
  url: capabilities/pact-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/pact-foundation/pact_broker/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/pact-foundation/pact_broker/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/pact-foundation/pact_broker/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/pact-foundation/pact_broker/blob/master/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/pact-foundation/pact_broker/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/pact/agentic-access/pact-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pact-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pact/security/pact-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pact-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pact/authentication/pact-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pact-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pact
- group: company
  title: ''
  type: Website
  url: https://pact.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pact.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pact-foundation
- group: operate
  title: ''
  type: Slack
  url: https://pact-foundation.slack.com
- group: company
  title: ''
  type: Blog
  url: https://docs.pact.io/blog
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.pact.io/llms.txt
created: '2026-03-25'
description: Pact is an open source contract testing framework that verifies API consumer-provider interactions with support for Ruby, Java, .NET, JavaScript, Go, and Python. Pact Broker provides a hypermedia-driven HAL API for storing, retrieving, and verifying contracts between services.
finops:
- has_sources: false
  method: generated
  name: Pact Finops
  primary_unit: request
  service_category: API
  slug: pact-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pact.png
layout: provider
modified: '2026-04-28'
name: Pact
nav: Providers
network: true
overview: 'Pact publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Index API, Pacticipants API, Pacts API, and 3 more. Tagged areas include Contract Testing, Open Source, and Testing.


  The Pact catalog on APIs.io includes 1 Spectral governance ruleset.


  Pact''s developer surface includes authentication, documentation, engineering blog, and 16 more developer resources.'
plans:
- name: Pact Plans Pricing
  plan_count: 3
  slug: pact-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 5
  name: Pact Rate Limits
  slug: pact-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Pact API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: pact-rules
score:
  band: thin
  composite: 32.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    - against: base
      contribution: 3.64
      facet: open_source
      score: 65.0
      weight: 0.1
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 28.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.51
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.5
    catalog_earned_first_party: 0.0
    catalog_gap: 77.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 44.7
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 65.0
  previous_composite: 32.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/pact/pact-2026-06-20T191316.png
security:
- kind: authentication
  name: Pact Authentication
  slug: pact-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Pact Domain Security
  slug: pact-domain-security
  summary_line: TLSv1.3 · HSTS
slug: pact
tags:
- Contract Testing
- Open Source
- Testing
website: https://pact.io
---
