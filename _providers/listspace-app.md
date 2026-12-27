---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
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
    idempotency: documented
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API for Listspace platform
  name: Listspace API
  slug: listspace-api
- baseURL: https://api.listspace.app/v1
  baseurl_source: declared
  description: 'Listspace API as documented publicly: 96 operations. Contract generated from the documentation by API Evangelist (2026-11-17); not the provider''s own document.'
  name: Listspace API
  slug: listspace-app-api
artifact_total: 15
common:
- group: commercial
  href: https://artifacts.apis.io/listspace-app/plans/listspace-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/listspace-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/listspace-app/rules/listspace-app-rules.yml
  title: ''
  type: Spectral
  url: rules/listspace-app-rules.yml
- group: design
  href: https://artifacts.apis.io/listspace-app/json-ld/listspace-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/listspace-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/listspace-app/vocabulary/listspace-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/listspace-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/listspace-app/data-model/listspace-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/listspace-app-data-model.yml
- group: operate
  href: https://artifacts.apis.io/listspace-app/changelog/listspace-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/listspace-app-changelog.yml
- group: design
  href: https://artifacts.apis.io/listspace-app/conventions/listspace-app-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/listspace-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/listspace-app/conventions/listspace-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/listspace-app-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://listspace.app/trust
- group: auth
  title: ''
  type: Security
  url: https://listspace.app/trust#disclosure
- group: auth
  href: https://artifacts.apis.io/listspace-app/authentication/listspace-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/listspace-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/listspace-app/conformance/listspace-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/listspace-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/listspace-app/llms/listspace-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/listspace-app-llms.txt
- group: auth
  href: https://artifacts.apis.io/listspace-app/well-known/listspace-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/listspace-app-security.txt
- group: agent
  href: https://artifacts.apis.io/listspace-app/well-known/listspace-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/listspace-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/listspace-app/hosts/listspace-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/listspace-app-hosts.yml
- group: build
  href: https://artifacts.apis.io/listspace-app/packages/listspace-app-packages.yml
  title: ''
  type: SDKs
  url: packages/listspace-app-packages.yml
- group: build
  href: https://artifacts.apis.io/listspace-app/packages/listspace-app-packages.yml
  title: ''
  type: Packages
  url: packages/listspace-app-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://listspace.app/terms
- group: operate
  title: ''
  type: Support
  url: https://listspace.app/help
- group: operate
  title: ''
  type: Roadmap
  url: https://listspace.app/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://listspace.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://listspace.app/pricing
- group: start
  title: ''
  type: Login
  url: https://listspace.app/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/listspace
- group: docs
  title: ''
  type: Documentation
  url: https://listspace.app/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://listspace.app/use-cases/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://listspace.app/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://listspace.app/setup
- group: auth
  href: https://artifacts.apis.io/listspace-app/security/listspace-app-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/listspace-app-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/listspace-app/security/listspace-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/listspace-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/listspace-app/security/listspace-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/listspace-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://listspace.app/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/listspace/listspace-agent
coverage:
  checked: '2026-11-17'
  detail: API reference page is HTML with example curl commands but no machine‑readable OpenAPI/AsyncAPI spec.
  evidence:
  - status: 200
    url: https://listspace.app/docs/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-17'
description: Listspace provides a collaborative board where AI agents can read, store, and stay updated on shared information. Founded by Jordi Buskermolen, it aims to give each AI a consistent, current picture of data, enabling better decision-making and coordination across multiple agents. The platform offers tools for memory management, real‑time updates, and easy integration into AI workflows, positioning itself as a foundational service for building intelligent, memory‑aware applications.
image: https://listspace.app/og-image.png?v=2
json_schemas:
- name: GetV1UploadsLsuK3Response
  property_count: 1
  slug: listspace-app-get-v1-uploads-lsu-k3-response
- name: PatchBoardsBoardidRequest
  property_count: 3
  slug: listspace-app-patch-boards-boardid-request
- name: PostBoardsBoardidListsRequest
  property_count: 2
  slug: listspace-app-post-boards-boardid-lists-request
- name: PostBoardsRequest
  property_count: 6
  slug: listspace-app-post-boards-request
- name: PostListsListidSortRequest
  property_count: 2
  slug: listspace-app-post-lists-listid-sort-request
- name: PostV1UploadsLsuHk2K3Response
  property_count: 1
  slug: listspace-app-post-v1-uploads-lsu-hk2-k3-response
jsonld:
- class_count: 18
  name: Listspace App Context
  property_count: 16
  slug: listspace-app-context
layout: provider
modified: '2026-11-17'
name: Listspace
nav: Providers
network: true
overview: 'Listspace is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Collaboration, Memory, Agents, and Platform.


  The Listspace catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Listspace''s developer surface includes changelog, authentication, support, pricing, documentation, getting-started guide, and 28 more developer resources.'
plans:
- name: Listspace Plans Pricing
  plan_count: 5
  slug: listspace-app-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Listspace API Rules
  rule_count: 44
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 3
  slug: listspace-app-rules
score:
  band: developing
  composite: 53.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    base: 50.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.34
  coverage:
    artifact_dirs: 23
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 30.1
    developer_ergonomics: 59.8
    discoverability: 75.0
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.3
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
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/listspace-app/listspace-app-2026-12-08T224929.png
security:
- kind: authentication
  name: Listspace Authentication
  slug: listspace-app-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Listspace Domain Security
  slug: listspace-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Listspace Vulnerability Disclosure
  slug: listspace-app-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Listspace Trust Center
  slug: listspace-app-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: listspace-app
tags:
- Artificial Intelligence
- Collaboration
- Memory
- Agents
- Platform
website: https://listspace.app/
---
