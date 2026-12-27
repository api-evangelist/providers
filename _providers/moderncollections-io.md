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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The surface integrators use to place overdue invoices, track outreach, reconcile payments, and act on collections programmatically.
  name: Modern Collections External REST API
  slug: modern-collections-external-rest-api
- baseURL: https://api.moderncollections.io
  baseurl_source: declared
  description: Modern Collections API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-19); not the provider's own document.
  name: Modern Collections API
  slug: moderncollections-io-api
artifact_total: 18
asyncapis:
- description: ''
  name: Moderncollections Io Webhooks
  slug: moderncollections-io-webhooks
common:
- group: build
  href: https://artifacts.apis.io/moderncollections-io/integrations/moderncollections-io-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/moderncollections-io-integration-edges.yml
- group: start
  title: ''
  type: Sandbox
  url: https://moderncollections.io/sandbox
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/moderncollections
- group: other
  href: https://artifacts.apis.io/moderncollections-io/capabilities/moderncollections-io-capability-edges.yml
  title: Modern Collections Business Capability Map
  type: CapabilityMap
  url: capabilities/moderncollections-io-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/moderncollections-io/rules/moderncollections-io-rules.yml
  title: ''
  type: Spectral
  url: rules/moderncollections-io-rules.yml
- group: design
  href: https://artifacts.apis.io/moderncollections-io/json-ld/moderncollections-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/moderncollections-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/moderncollections-io/vocabulary/moderncollections-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/moderncollections-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/moderncollections-io/asyncapi/moderncollections-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/moderncollections-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/moderncollections-io/data-model/moderncollections-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/moderncollections-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/moderncollections-io/cli/moderncollections-io-cli.yml
  title: ''
  type: CLI
  url: cli/moderncollections-io-cli.yml
- group: design
  href: https://artifacts.apis.io/moderncollections-io/conventions/moderncollections-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/moderncollections-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/moderncollections-io/conventions/moderncollections-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/moderncollections-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/moderncollections-io/security/moderncollections-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/moderncollections-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/moderncollections-io/authentication/moderncollections-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/moderncollections-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/moderncollections-io/conformance/moderncollections-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/moderncollections-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/moderncollections-io/llms/moderncollections-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/moderncollections-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/moderncollections-io/well-known/moderncollections-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/moderncollections-io-security.txt
- group: auth
  href: https://artifacts.apis.io/moderncollections-io/well-known/moderncollections-io-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/moderncollections-io-app-security.txt
- group: agent
  href: https://artifacts.apis.io/moderncollections-io/well-known/moderncollections-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/moderncollections-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/moderncollections-io/hosts/moderncollections-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/moderncollections-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/moderncollections-io/vendors/moderncollections-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/moderncollections-io-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://moderncollections.io/trust/security
- group: operate
  title: ''
  type: Support
  url: https://help.moderncollections.io
- group: start
  title: ''
  type: Login
  url: https://moderncollections.io/sign-in
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.moderncollections.io/
- group: auth
  href: https://artifacts.apis.io/moderncollections-io/security/moderncollections-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/moderncollections-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/moderncollections-io/security/moderncollections-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moderncollections-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://moderncollections.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.moderncollections.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.moderncollections.io/rest-api/modern-collections-external-rest-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.moderncollections.io/getting-started/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://moderncollections.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://moderncollections.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://moderncollections.io/legal/privacy
coverage:
  checked: '2026-12-16'
  detail: Documentation is served via GitBook with HTML shells; no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://docs.moderncollections.io/rest-api/modern-collections-external-rest-api
  - status: 200
    url: https://moderncollections.io/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-19'
description: Modern Collections is a third-party B2B invoice collection agency. Platforms can submit overdue invoices through its API and receive updates on outreach, disputes and payments. Modern Collections, Inc. does the collection outreach itself, using AI voice and email agents that collect unpaid invoices on behalf of the businesses that place them; it is a collection service, not software a finance team operates.
image: https://moderncollections.io/brand/og-card.png
json_schemas:
- name: GetV1ExportsJobidResponse
  property_count: 10
  slug: moderncollections-io-get-v1-exports-jobid-response
- name: GetV1PartnerResponse
  property_count: 17
  slug: moderncollections-io-get-v1-partner-response
- name: GetV1PartnerStatementsStatementidLinesResponse
  property_count: 16
  slug: moderncollections-io-get-v1-partner-statements-statementid-lines-response
- name: GetV1PlacementsPlacementidImproveResponse
  property_count: 14
  slug: moderncollections-io-get-v1-placements-placementid-improve-response
- name: GetV1PlacementsPlacementidResponse
  property_count: 49
  slug: moderncollections-io-get-v1-placements-placementid-response
- name: PostV1IntakeCsvPreviewResponse
  property_count: 10
  slug: moderncollections-io-post-v1-intake-csv-preview-response
- name: PostV1IntakeFileResponse
  property_count: 9
  slug: moderncollections-io-post-v1-intake-file-response
- name: PostV1IntakeIdentityReviewsReviewidResolveResponse
  property_count: 11
  slug: moderncollections-io-post-v1-intake-identity-reviews-reviewid-resolve-response
- name: PostV1PlacementsRequest
  property_count: 14
  slug: moderncollections-io-post-v1-placements-request
- name: PostV1PlacementsResponse
  property_count: 11
  slug: moderncollections-io-post-v1-placements-response
jsonld:
- class_count: 27
  name: Moderncollections Io Context
  property_count: 114
  slug: moderncollections-io-context
layout: provider
modified: '2026-12-16'
name: Modern Collections
nav: Providers
network: true
overview: 'Modern Collections is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Collection, Software-as-a-Service, and Payments.


  The Modern Collections catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Modern Collections'' developer surface includes sandbox, CLI, authentication, support, documentation, API reference, getting-started guide, and 27 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Modern Collections API Rules
  rule_count: 46
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 5
  slug: moderncollections-io-rules
score:
  band: developing
  composite: 45.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.27
      facet: regulatory
      mean: 19.5
      score: 34.6
      weight: 0.15
    base: 43.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.93
  coverage:
    artifact_dirs: 22
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 36.8
    developer_ergonomics: 65.1
    discoverability: 75.0
    operational_transparency: 21.4
  previous_composite: 45.9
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
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 34.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Modern Collections Authentication
  slug: moderncollections-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Modern Collections Domain Security
  slug: moderncollections-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Modern Collections Vulnerability Disclosure
  slug: moderncollections-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: moderncollections-io
tags:
- Company
- Finance
- Collection
- Software-as-a-Service
- Payments
website: https://moderncollections.io/
---
