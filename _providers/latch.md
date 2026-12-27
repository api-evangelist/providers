---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 1
  name: Latch Agentic Access
  operation_count: 15
  slug: latch-agentic-access
  summary_line: 15 operations · 8 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://rest.latchaccess.com/access/sdk
  baseurl_source: declared
  description: User access management operations
  name: Latch Access Management API
  slug: latch-access-management-api
- baseURL: https://rest.latchaccess.com/access/sdk
  baseurl_source: declared
  description: Building operations
  name: Latch Buildings API
  slug: latch-buildings-api
- baseURL: https://rest.latchaccess.com/access/sdk
  baseurl_source: declared
  description: Door/Key and key operations
  name: Latch Doors and Keys API
  slug: latch-doors-and-keys-api
- baseURL: https://auth.prod.latch.com
  baseurl_source: declared
  description: Partner authentication operations
  name: Latch Partner Authentication API
  slug: latch-partner-authentication-api
- baseURL: https://auth.prod.latch.com
  baseurl_source: declared
  description: User authentication operations
  name: Latch User Authentication API
  slug: latch-user-authentication-api
- baseURL: https://rest.latchaccess.com/access/sdk
  baseurl_source: declared
  description: User operations
  name: Latch Users API
  slug: latch-users-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/latch/agentic-access/latch-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/latch-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/latch/rules/latch-rules.yml
  title: ''
  type: Spectral
  url: rules/latch-rules.yml
- group: design
  href: https://artifacts.apis.io/latch/json-ld/latch-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/latch-context.jsonld
- group: design
  href: https://artifacts.apis.io/latch/vocabulary/latch-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/latch-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/latch/data-model/latch-data-model.yml
  title: ''
  type: DataModel
  url: data-model/latch-data-model.yml
- group: operate
  href: https://artifacts.apis.io/latch/changelog/latch-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/latch-changelog.yml
- group: auth
  href: https://artifacts.apis.io/latch/authentication/latch-authentication.yml
  title: ''
  type: Authentication
  url: authentication/latch-authentication.yml
- group: design
  href: https://artifacts.apis.io/latch/errors/latch-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/latch-problem-types.yml
- group: design
  href: https://artifacts.apis.io/latch/conformance/latch-conformance.yml
  title: ''
  type: Conformance
  url: conformance/latch-conformance.yml
- group: agent
  href: https://artifacts.apis.io/latch/llms/latch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/latch-llms.txt
- group: agent
  href: https://artifacts.apis.io/latch/well-known/latch-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/latch-well-known.yml
- group: other
  href: https://artifacts.apis.io/latch/hosts/latch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/latch-hosts.yml
- group: other
  href: https://artifacts.apis.io/latch/vendors/latch-vendors.yml
  title: ''
  type: Vendors
  url: vendors/latch-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://door.com/policy/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://support.door.com/hc/en-us
- group: auth
  title: ''
  type: Security
  url: https://door.com/policy/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://door.com/policy/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://door.com/press
- group: docs
  title: ''
  type: APIReference
  url: https://developers.door.com/reference
- group: docs
  title: ''
  type: Documentation
  url: https://developers.door.com/
- group: auth
  href: https://artifacts.apis.io/latch/security/latch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/latch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://door.com/
created: '2026-12-05'
description: Latch provides smart access and building intelligence solutions for multifamily properties, enabling residents and property managers to control doors, intercoms, and other devices through a unified platform. Their hardware integrates with the DOOR app and OS, offering secure, remote access, visitor management, and automation features that enhance security and operational efficiency for property owners.
json_schemas:
- name: DoorsResponse
  property_count: 2
  slug: latch-doors-response
- name: PostUserRequest
  property_count: 12
  slug: latch-post-user-request
- name: PostUserResponse
  property_count: 2
  slug: latch-post-user-response
- name: ResidentsResponse
  property_count: 2
  slug: latch-residents-response
- name: UpdateUserDoorRequest
  property_count: 3
  slug: latch-update-user-door-request
- name: User
  property_count: 6
  slug: latch-user
jsonld:
- class_count: 35
  name: Latch Context
  property_count: 67
  slug: latch-context
layout: provider
modified: '2026-12-05'
name: Latch
nav: Providers
network: true
overview: 'Latch publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Access Management API, Buildings API, Doors and Keys API, and 3 more. Tagged areas include Company, Smart-Access, IoT, Property Management, and Security.


  The Latch catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Latch''s developer surface includes changelog, authentication, support, API reference, documentation, and 17 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Latch API Rules
  rule_count: 67
  severity_counts:
    error: 64
    hint: 0
    info: 2
    warn: 1
  slug: latch-rules
score:
  band: developing
  composite: 42.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.36
  coverage:
    artifact_dirs: 23
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 74.9
    developer_ergonomics: 32.6
    discoverability: 71.4
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/latch/latch-2026-12-08T223954.png
security:
- kind: authentication
  name: Latch Authentication
  slug: latch-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Latch Domain Security
  slug: latch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: latch
tags:
- Company
- Smart-Access
- IoT
- Property Management
- Security
website: https://door.com/
---
