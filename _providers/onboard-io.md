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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 321
  human_in_the_loop: 0
  name: Onboard Agentic Access
  operation_count: 848
  slug: onboard-io-agentic-access
  summary_line: 848 operations · 321 acting
api_count: 1
apis:
- baseURL: https://dev-rest.onboard.io
  baseurl_source: declared
  description: The Activity API from Onboard — 1 operation(s) for activity.
  name: Onboard Activity API
  slug: onboard-io-activity-api
- baseURL: https://dev-rest.onboard.io
  baseurl_source: declared
  description: The Assets API from Onboard — 6 operation(s) for assets.
  name: Onboard Assets API
  slug: onboard-io-assets-api
- baseURL: https://dev-rest.onboard.io
  baseurl_source: declared
  description: The Bots API from Onboard — 22 operation(s) for bots.
  name: Onboard Bots API
  slug: onboard-io-bots-api
- baseURL: https://dev-rest.onboard.io
  baseurl_source: declared
  description: The Comments API from Onboard — 11 operation(s) for comments.
  name: Onboard Comments API
  slug: onboard-io-comments-api
- baseURL: https://dev-rest.onboard.io
  baseurl_source: declared
  description: The Communication Records API from Onboard — 12 operation(s) for communication records.
  name: Onboard Communication Records API
  slug: onboard-io-communication-records-api
- baseURL: https://dev-rest.onboard.io
  baseurl_source: declared
  description: The Compliance API from Onboard — 30 operation(s) for compliance.
  name: Onboard Compliance API
  slug: onboard-io-compliance-api
- baseURL: https://dev-rest.onboard.io
  baseurl_source: declared
  description: The Conversations API from Onboard — 6 operation(s) for conversations.
  name: Onboard Conversations API
  slug: onboard-io-conversations-api
- baseURL: https://dev-rest.onboard.io
  baseurl_source: declared
  description: The Custom API from Onboard — 5 operation(s) for custom.
  name: Onboard Custom API
  slug: onboard-io-custom-api
- baseURL: https://dev-rest.onboard.io
  baseurl_source: declared
  description: The Email API from Onboard — 9 operation(s) for email.
  name: Onboard Email API
  slug: onboard-io-email-api
- baseURL: https://dev-rest.onboard.io
  baseurl_source: declared
  description: The Hooks API from Onboard — 4 operation(s) for hooks.
  name: Onboard Hooks API
  slug: onboard-io-hooks-api
- baseURL: https://dev-rest.onboard.io
  baseurl_source: declared
  description: The Knowledge Base API from Onboard — 7 operation(s) for knowledge base.
  name: Onboard Knowledge Base API
  slug: onboard-io-knowledge-base-api
- baseURL: https://dev-rest.onboard.io
  baseurl_source: declared
  description: The Map API from Onboard — 131 operation(s) for map.
  name: Onboard Map API
  slug: onboard-io-map-api
- baseURL: https://dev-rest.onboard.io
  baseurl_source: declared
  description: The Platform API from Onboard — 30 operation(s) for platform.
  name: Onboard Platform API
  slug: onboard-io-platform-api
- baseURL: https://dev-rest.onboard.io
  baseurl_source: declared
  description: The Stats API from Onboard — 19 operation(s) for stats.
  name: Onboard Stats API
  slug: onboard-io-stats-api
- baseURL: https://dev-rest.onboard.io
  baseurl_source: declared
  description: The Workflows API from Onboard — 12 operation(s) for workflows.
  name: Onboard Workflows API
  slug: onboard-io-workflows-api
artifact_total: 28
common:
- group: other
  href: https://artifacts.apis.io/onboard-io/capabilities/onboard-io-capability-edges.yml
  title: Onboard Business Capability Map
  type: CapabilityMap
  url: capabilities/onboard-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/onboard-io/agentic-access/onboard-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/onboard-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/onboard-io/rules/onboard-io-rules.yml
  title: ''
  type: Spectral
  url: rules/onboard-io-rules.yml
- group: design
  href: https://artifacts.apis.io/onboard-io/json-ld/onboard-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/onboard-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/onboard-io/vocabulary/onboard-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/onboard-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/onboard-io/data-model/onboard-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/onboard-io-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.onboard.io/
- group: auth
  href: https://artifacts.apis.io/onboard-io/security/onboard-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/onboard-io-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/onboard-io/errors/onboard-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/onboard-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/onboard-io/conformance/onboard-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/onboard-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/onboard-io/llms/onboard-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onboard-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/onboard-io/well-known/onboard-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/onboard-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/onboard-io/hosts/onboard-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/onboard-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/onboard-io/vendors/onboard-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/onboard-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://onboard.io/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://onboard.io/support
- group: operate
  title: ''
  type: StatusPage
  url: https://onboard.statuspage.io
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://onboard.io/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://onboard.io/pricing
- group: start
  title: ''
  type: Login
  url: https://auth.onboard.io/u/login
- group: company
  title: ''
  type: Blog
  url: https://onboard.io/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.onboard.io/docs/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.onboard.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.onboard.io/docs/api-reference
- group: auth
  href: https://artifacts.apis.io/onboard-io/authentication/onboard-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/onboard-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/onboard-io/security/onboard-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/onboard-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/onboard-io/security/onboard-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/onboard-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/onboard-io/security/onboard-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onboard-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://onboard.io/
created: '2026-11-19'
description: Onboard provides customer onboarding software for success teams, enabling B2B teams to standardize launches, reduce time-to-value, and gain visibility into onboarding processes. The platform offers integrated interfaces, AI onboarding, dashboards, customer portals, document signing, and extensive integrations with CRM and other tools, helping teams replace spreadsheets with repeatable, scalable workflows.
image: https://onboard.io/img/asset/YXNzZXRzL29nLSgxKS5wbmc/og-%281%29.png?p=seo_pro_og&s=5f864a86ce3cf6e35e2aab41ffb68cd0
json_schemas:
- name: HistoryMapTasksSerializer
  property_count: 27
  slug: onboard-io-history-map-tasks-serializer
- name: RoadmapTaskSerializer
  property_count: 69
  slug: onboard-io-roadmap-task-serializer
- name: TaskSerializer
  property_count: 46
  slug: onboard-io-task-serializer
- name: TeamTaskSerializer
  property_count: 31
  slug: onboard-io-team-task-serializer
- name: WorkflowRecipeSerializer
  property_count: 11
  slug: onboard-io-workflow-recipe-serializer
- name: WorkflowSerializer
  property_count: 22
  slug: onboard-io-workflow-serializer
jsonld:
- class_count: 120
  name: Onboard Io Context
  property_count: 193
  slug: onboard-io-context
layout: provider
modified: '2026-11-19'
name: Onboard
nav: Providers
network: true
overview: 'Onboard publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Activity API, Assets API, Bots API, and 12 more. Tagged areas include Company, Customer Onboarding, Software-as-a-Service, B2B, and Integration.


  The Onboard catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Onboard''s developer surface includes support, pricing, engineering blog, getting-started guide, documentation, API reference, authentication, and 22 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Onboard API Rules
  rule_count: 50
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 5
  slug: onboard-io-rules
score:
  band: developing
  composite: 52.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.17
      facet: regulatory
      mean: 15.1
      score: 36.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.77
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 72.7
    developer_ergonomics: 46.5
    discoverability: 73.2
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Onboard Authentication
  slug: onboard-io-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Onboard Domain Security
  slug: onboard-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Onboard Vulnerability Disclosure
  slug: onboard-io-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Onboard Trust Center
  slug: onboard-io-trust-center
  summary_line: SOC 2, GDPR
slug: onboard-io
tags:
- Company
- Customer Onboarding
- Software-as-a-Service
- B2B
- Integration
- Artificial Intelligence
website: https://onboard.io/
---
