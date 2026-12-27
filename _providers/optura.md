---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://{platformAddress}/api/v1
  baseurl_source: declared
  description: The Optura Platform API lets an outside system or an agentic workflow list and read use cases with their value drivers, viability answers and approval requests, list, download and upload use-case atta
  name: Optura Platform API
  slug: optura-api
artifact_total: 18
common:
- group: operate
  href: https://artifacts.apis.io/optura/rate-limits/optura-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/optura-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/optura/rules/optura-rules.yml
  title: ''
  type: Spectral
  url: rules/optura-rules.yml
- group: design
  href: https://artifacts.apis.io/optura/json-ld/optura-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/optura-context.jsonld
- group: design
  href: https://artifacts.apis.io/optura/vocabulary/optura-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/optura-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/optura/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/optura/data-model/optura-data-model.yml
  title: ''
  type: DataModel
  url: data-model/optura-data-model.yml
- group: operate
  href: https://artifacts.apis.io/optura/changelog/optura-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/optura-changelog.yml
- group: design
  href: https://artifacts.apis.io/optura/conventions/optura-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/optura-conventions.yml
- group: design
  href: https://artifacts.apis.io/optura/conventions/optura-conventions.yml
  title: ''
  type: Conventions
  url: conventions/optura-conventions.yml
- group: auth
  href: https://artifacts.apis.io/optura/security/optura-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/optura-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/optura/security/optura-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/optura-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/optura/authentication/optura-authentication.yml
  title: ''
  type: Authentication
  url: authentication/optura-authentication.yml
- group: auth
  href: https://artifacts.apis.io/optura/scopes/optura-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/optura-scopes.yml
- group: design
  href: https://artifacts.apis.io/optura/lifecycle/optura-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/optura-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/optura/errors/optura-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/optura-problem-types.yml
- group: design
  href: https://artifacts.apis.io/optura/conformance/optura-conformance.yml
  title: ''
  type: Conformance
  url: conformance/optura-conformance.yml
- group: agent
  href: https://artifacts.apis.io/optura/llms/optura-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/optura-llms.txt
- group: auth
  href: https://artifacts.apis.io/optura/well-known/optura-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/optura-security.txt
- group: agent
  href: https://artifacts.apis.io/optura/well-known/optura-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/optura-well-known.yml
- group: other
  href: https://artifacts.apis.io/optura/hosts/optura-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/optura-hosts.yml
- group: build
  href: https://artifacts.apis.io/optura/integrations/optura-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/optura-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/optura/vendors/optura-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/optura-vendors.yml
- group: build
  href: https://artifacts.apis.io/optura/packages/optura-packages.yml
  title: ''
  type: SDKs
  url: packages/optura-packages.yml
- group: build
  href: https://artifacts.apis.io/optura/packages/optura-packages.yml
  title: ''
  type: Packages
  url: packages/optura-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.optura.ai/
- group: other
  title: ''
  type: Leadership
  url: https://optura.ai/team/jon-kaplan/
- group: auth
  href: https://artifacts.apis.io/optura/security/optura-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/optura-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/optura/security/optura-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/optura-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://optura.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.optura.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.optura.ai/settings/service-accounts
- group: start
  title: ''
  type: GettingStarted
  url: https://optura.ai/get-started/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.optura.ai/whats-new
- group: company
  title: ''
  type: Newsroom
  url: https://optura.ai/newsroom/
- group: company
  title: ''
  type: Blog
  url: https://optura.ai/resources/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://optura.ai/privacy/
- group: company
  title: ''
  type: Careers
  url: https://careers.kula.ai/optura
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/optura-ai-tf
- group: other
  title: ''
  type: SBOM
  url: https://docs.optura.ai/deployment/security/container-security
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://optura.ai/privacy/
- group: other
  title: ''
  type: DataResidency
  url: https://docs.optura.ai/deployment
created: '2026-12-23'
description: Optura is an enterprise healthcare AI platform that helps health systems and payers fund the right AI initiatives, govern them inside their own cloud account, and measure the return on each one through its ROAI framework. The platform runs privately in the customer's AWS, Azure or GCP account, is operated by Optura through GitOps, and exposes a Platform API (OAuth 2.0 client-credentials service accounts) for reading use cases, value drivers, approvals and attachments, creating tasks and recording task executions. Backed by Salesforce Ventures and Susa Ventures.
image: https://optura.ai/wp-content/themes/optura.ai-theme/assets/og-default.png
json_schemas:
- name: GetApiV1UseCasesIdAttachmentsResponse
  property_count: 2
  slug: optura-get-api-v1-use-cases-id-attachments-response
- name: PostApiAuthOauth2TokenRequest
  property_count: 3
  slug: optura-post-api-auth-oauth2-token-request
- name: PostApiAuthOauth2TokenResponse
  property_count: 2
  slug: optura-post-api-auth-oauth2-token-response
- name: PostApiTasksTaskidExecutionsRequest
  property_count: 2
  slug: optura-post-api-tasks-taskid-executions-request
- name: PostApiTasksTaskidRequest
  property_count: 2
  slug: optura-post-api-tasks-taskid-request
- name: PostApiV1UseCasesIdTasksResponse
  property_count: 2
  slug: optura-post-api-v1-use-cases-id-tasks-response
jsonld:
- class_count: 14
  name: Optura Context
  property_count: 16
  slug: optura-context
layout: provider
modified: '2026-12-23'
name: Optura
nav: Providers
network: true
overview: 'Optura is listed with 1 API on the [APIs.io](https://apis.io/) network: Platform API. Tagged areas include Company, Healthcare, Artificial Intelligence, AI Governance, and ROI Measurement.


  The Optura catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Optura''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 35 more developer resources.'
plans:
- name: Optura Plans Pricing
  plan_count: 0
  slug: optura-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 1
  name: Optura Rate Limits
  slug: optura-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Optura API Rules
  rule_count: 51
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 3
  slug: optura-rules
scopes:
- name: Optura Scopes
  scope_count: 9
  slug: optura-scopes
  summary_line: 9 scopes
score:
  band: developing
  composite: 42.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.27
      facet: regulatory
      mean: 12.1
      score: 40.6
      weight: 0.15
    base: 37.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.03
  coverage:
    artifact_dirs: 26
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 14.9
    contract_governance: 22.0
    contract_quality: 28.0
    developer_ergonomics: 50.6
    discoverability: 88.3
    operational_transparency: 47.6
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 40.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Optura Authentication
  slug: optura-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Optura Domain Security
  slug: optura-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Optura Vulnerability Disclosure
  slug: optura-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Optura Trust Center
  slug: optura-trust-center
  summary_line: trust center published
skill_count: 2
skills:
- name: optura-create-task-and-report-execution
  slug: optura-create-task-and-report-execution
  url: https://artifacts.apis.io/optura/skills/optura-create-task-and-report-execution.md
- name: optura-update-use-case-data-points
  slug: optura-update-use-case-data-points
  url: https://artifacts.apis.io/optura/skills/optura-update-use-case-data-points.md
slug: optura
tags:
- Company
- Healthcare
- Artificial Intelligence
- AI Governance
- ROI Measurement
- Enterprise Software
- Self-Hosted
website: https://optura.ai
---
