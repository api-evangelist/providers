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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Ternivo travel planning platform, documented at the developer portal.
  name: Ternivo API
  slug: ternivo-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/ternivo-app/llms/ternivo-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ternivo-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/ternivo-app/well-known/ternivo-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ternivo-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/ternivo-app/hosts/ternivo-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ternivo-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/ternivo-app/vendors/ternivo-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ternivo-app-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://ternivo.app/security
- group: company
  title: ''
  type: Newsroom
  url: https://ternivo.app/press
- group: docs
  title: ''
  type: Documentation
  url: https://ternivo.app/guides/travel-app-for-complex-trips
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ternivo.app/developers
- group: auth
  href: https://artifacts.apis.io/ternivo-app/security/ternivo-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ternivo-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ternivo-app/security/ternivo-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ternivo-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ternivo.app/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ternivo.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ternivo.app/terms
- group: operate
  title: ''
  type: Support
  url: https://ternivo.app/support
- group: start
  title: ''
  type: GettingStarted
  url: https://ternivo.app/signup
coverage:
  checked: '2026-11-27'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec found on any discovered host.
  evidence:
  - status: 0
    url: https://api.ternivo.app/openapi.json
  - status: 404
    url: https://ternivo.app/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Ternivo is a travel planning platform that consolidates reservations, flights, itineraries, documents, and travel plans into a single, automated experience. Users can forward reservation emails, manage trip details, receive real‑time flight alerts, and share trips with others while keeping data private. The service emphasizes privacy, security, and offline access, offering both web and iPhone applications.
json_schemas:
- name: PostFunctionsV1ConnectPostsRequest
  property_count: 3
  slug: ternivo-app-post-functions-v1-connect-posts-request
jsonld:
- class_count: 1
  name: Ternivo App Context
  property_count: 3
  slug: ternivo-app-context
layout: provider
modified: '2026-11-26'
name: Ternivo
nav: Providers
network: true
overview: 'Ternivo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Trip Planning, Privacy, Mobile App, and Automation.


  The Ternivo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ternivo''s developer surface includes documentation, support, getting-started guide, and 12 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: Ternivo API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: ternivo-app-rules
score:
  band: emerging
  composite: 23.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 22.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.57
  coverage:
    artifact_dirs: 18
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 7.9
    developer_ergonomics: 34.9
    discoverability: 62.5
    operational_transparency: 9.5
  previous_composite: 23.6
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ternivo Domain Security
  slug: ternivo-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ternivo Vulnerability Disclosure
  slug: ternivo-app-vulnerability-disclosure
  summary_line: no policy recorded
slug: ternivo-app
tags:
- Travel
- Trip Planning
- Privacy
- Mobile App
- Automation
website: https://ternivo.app/
---
