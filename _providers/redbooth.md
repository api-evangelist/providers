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
  band: agent-ready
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Redbooth API provides programmatic access to project management features such as tasks, projects, and collaboration tools. Documentation is at the developer portal.
  name: Redbooth API
  slug: redbooth-api-2
- baseURL: https://redbooth.com
  baseurl_source: declared
  description: Redbooth API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-17); not the provider's own document.
  name: Redbooth API
  slug: redbooth-api
artifact_total: 15
common:
- group: commercial
  href: https://artifacts.apis.io/redbooth/plans/redbooth-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/redbooth-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/redbooth/rules/redbooth-rules.yml
  title: ''
  type: Spectral
  url: rules/redbooth-rules.yml
- group: design
  href: https://artifacts.apis.io/redbooth/json-ld/redbooth-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/redbooth-context.jsonld
- group: design
  href: https://artifacts.apis.io/redbooth/vocabulary/redbooth-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/redbooth-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/redbooth/data-model/redbooth-data-model.yml
  title: ''
  type: DataModel
  url: data-model/redbooth-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://redbooth.com/security
- group: auth
  href: https://artifacts.apis.io/redbooth/security/redbooth-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/redbooth-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/redbooth/authentication/redbooth-authentication.yml
  title: ''
  type: Authentication
  url: authentication/redbooth-authentication.yml
- group: design
  href: https://artifacts.apis.io/redbooth/conformance/redbooth-conformance.yml
  title: ''
  type: Conformance
  url: conformance/redbooth-conformance.yml
- group: agent
  href: https://artifacts.apis.io/redbooth/well-known/redbooth-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/redbooth-well-known.yml
- group: other
  href: https://artifacts.apis.io/redbooth/hosts/redbooth-hosts.yml
  title: ''
  type: Hosts
  url: hosts/redbooth-hosts.yml
- group: other
  href: https://artifacts.apis.io/redbooth/vendors/redbooth-vendors.yml
  title: ''
  type: Vendors
  url: vendors/redbooth-vendors.yml
- group: build
  href: https://artifacts.apis.io/redbooth/packages/redbooth-packages.yml
  title: ''
  type: SDKs
  url: packages/redbooth-packages.yml
- group: build
  href: https://artifacts.apis.io/redbooth/packages/redbooth-packages.yml
  title: ''
  type: Packages
  url: packages/redbooth-packages.yml
- group: start
  title: ''
  type: Sandbox
  url: https://redbooth.com/api/console/
- group: company
  title: ''
  type: Newsroom
  url: https://redbooth.com/media/press-kit
- group: start
  title: ''
  type: GettingStarted
  url: https://redbooth.com/api/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/redbooth
- group: auth
  href: https://artifacts.apis.io/redbooth/security/redbooth-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/redbooth-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/redbooth/security/redbooth-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/redbooth-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/redbooth/security/redbooth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/redbooth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://redbooth.com
- group: docs
  title: ''
  type: Documentation
  url: https://redbooth.com/api
- group: docs
  title: ''
  type: APIReference
  url: https://redbooth.com/api
- group: company
  title: ''
  type: Blog
  url: https://redbooth.com/posts
- group: commercial
  title: ''
  type: Pricing
  url: https://redbooth.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://redbooth.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://redbooth.com/security
- group: operate
  title: ''
  type: Support
  url: https://support.redbooth.com/hc/en-us
- group: start
  title: ''
  type: SignUp
  url: https://redbooth.com/signup
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://redbooth.com/api/mcp
  - status: 401
    url: https://support.redbooth.com/mcp
  - status: 200
    url: https://redbooth.com
  reason: partner-login
  state: gated
created: '2026-12-17'
description: Redbooth provides a cloud‑based project management platform that enables teams to collaborate through Kanban boards, Gantt charts, workload reports, and integrated team chat. The service offers AI‑enhanced features, a free tier for up to two users, and a 14‑day trial of all business functionalities, positioning itself as a versatile solution for task organization and team communication.
image: https://redbooth.com/v_assets/home/home_banner_01.webp
json_schemas:
- name: GetFilesResponse
  property_count: 9
  slug: redbooth-get-files-response
- name: GetProjectsIdResponse
  property_count: 8
  slug: redbooth-get-projects-id-response
- name: PostNotesRequest
  property_count: 5
  slug: redbooth-post-notes-request
- name: PutFilesIdRequest
  property_count: 8
  slug: redbooth-put-files-id-request
- name: PutMeRequest
  property_count: 6
  slug: redbooth-put-me-request
- name: PutNotesIdRequest
  property_count: 4
  slug: redbooth-put-notes-id-request
jsonld:
- class_count: 55
  name: Redbooth Context
  property_count: 38
  slug: redbooth-context
layout: provider
modified: '2026-12-17'
name: Redbooth
nav: Providers
network: true
overview: 'Redbooth is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Project Management, Collaboration, Software-as-a-Service, and Productivity.


  The Redbooth catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Redbooth''s developer surface includes authentication, sandbox, getting-started guide, documentation, API reference, engineering blog, pricing, and 23 more developer resources.'
plans:
- name: Redbooth Plans Pricing
  plan_count: 4
  slug: redbooth-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Redbooth API Rules
  rule_count: 47
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 4
  slug: redbooth-rules
score:
  band: developing
  composite: 48.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    base: 45.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.89
  coverage:
    artifact_dirs: 18
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 60.5
    discoverability: 67.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Redbooth Authentication
  slug: redbooth-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Redbooth Domain Security
  slug: redbooth-domain-security
  summary_line: TLSv1.2 · DMARC
- kind: vulnerability-disclosure
  name: Redbooth Vulnerability Disclosure
  slug: redbooth-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Redbooth Trust Center
  slug: redbooth-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
slug: redbooth
tags:
- Company
- Project Management
- Collaboration
- Software-as-a-Service
- Productivity
website: https://redbooth.com
---
