---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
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
    pagination_ratio: false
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
  score: 37.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 41
  human_in_the_loop: 0
  name: Rulebricks Agentic Access
  operation_count: 62
  slug: rulebricks-agentic-access
  summary_line: 62 operations · 41 acting
api_count: 1
apis:
- baseURL: https://rulebricks.com/api/v1
  baseurl_source: declared
  description: Administrative operations for managing rules, flows, folders, and usage
  name: Rulebricks Assets API
  slug: rulebricks-assets-api
- baseURL: https://rulebricks.com/api/v1
  baseurl_source: declared
  description: Operations for managing and interacting with live Context instances
  name: Rulebricks Contexts API
  slug: rulebricks-contexts-api
- baseURL: https://rulebricks.com/api/v1
  baseurl_source: declared
  description: Query highly detailed logs of prior rule executions within the configured retention window
  name: Rulebricks Decisions API
  slug: rulebricks-decisions-api
- baseURL: https://rulebricks.com/api/v1
  baseurl_source: declared
  description: Operations for executing flows, which are sequences of rules and external actions
  name: Rulebricks Flows API
  slug: rulebricks-flows-api
- baseURL: https://rulebricks.com/api/v1
  baseurl_source: declared
  description: (Self-hosted only) Operations for managing Rulebricks infrastructure
  name: Rulebricks Infrastructure API
  slug: rulebricks-infrastructure-api
- baseURL: https://rulebricks.com/api/v1
  baseurl_source: declared
  description: Operations for managing workspace objects (JSON Schemas)
  name: Rulebricks Objects API
  slug: rulebricks-objects-api
- baseURL: https://rulebricks.com/api/v1
  baseurl_source: declared
  description: Operations for efficiently executing individual rules in different formats
  name: Rulebricks Rules API
  slug: rulebricks-rules-api
- baseURL: https://rulebricks.com/api/v1
  baseurl_source: declared
  description: Administrative operations for programmatically managing test suites for rules and flows
  name: Rulebricks Tests API
  slug: rulebricks-tests-api
- baseURL: https://rulebricks.com/api/v1
  baseurl_source: declared
  description: Operations for managing users on your team and their permissions
  name: Rulebricks Users API
  slug: rulebricks-users-api
- baseURL: https://rulebricks.com/api/v1
  baseurl_source: declared
  description: Operations for managing vocabulary values referenced in rules
  name: Rulebricks Values API
  slug: rulebricks-values-api
artifact_total: 30
common:
- group: agent
  href: https://artifacts.apis.io/rulebricks/agentic-access/rulebricks-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rulebricks-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/rulebricks/rate-limits/rulebricks-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rulebricks-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rulebricks/plans/rulebricks-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rulebricks-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rulebricks/rules/rulebricks-rules.yml
  title: ''
  type: Spectral
  url: rules/rulebricks-rules.yml
- group: design
  href: https://artifacts.apis.io/rulebricks/json-ld/rulebricks-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rulebricks-context.jsonld
- group: design
  href: https://artifacts.apis.io/rulebricks/vocabulary/rulebricks-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rulebricks-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/rulebricks/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rulebricks/data-model/rulebricks-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rulebricks-data-model.yml
- group: design
  href: https://artifacts.apis.io/rulebricks/components/rulebricks-components.yml
  title: ''
  type: Components
  url: components/rulebricks-components.yml
- group: build
  href: https://artifacts.apis.io/rulebricks/cli/rulebricks-cli.yml
  title: ''
  type: CLI
  url: cli/rulebricks-cli.yml
- group: operate
  href: https://artifacts.apis.io/rulebricks/changelog/rulebricks-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/rulebricks-changelog.yml
- group: design
  href: https://artifacts.apis.io/rulebricks/conventions/rulebricks-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/rulebricks-conventions.yml
- group: design
  href: https://artifacts.apis.io/rulebricks/conventions/rulebricks-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rulebricks-conventions.yml
- group: start
  href: https://artifacts.apis.io/rulebricks/sandbox/rulebricks-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/rulebricks-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.rulebricks.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.rulebricks.com/
- group: design
  href: https://artifacts.apis.io/rulebricks/lifecycle/rulebricks-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rulebricks-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/rulebricks/errors/rulebricks-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rulebricks-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rulebricks/conformance/rulebricks-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rulebricks-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rulebricks/llms/rulebricks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rulebricks-llms.txt
- group: other
  href: https://artifacts.apis.io/rulebricks/hosts/rulebricks-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rulebricks-hosts.yml
- group: build
  href: https://artifacts.apis.io/rulebricks/integrations/rulebricks-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/rulebricks-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/rulebricks/vendors/rulebricks-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rulebricks-vendors.yml
- group: build
  href: https://artifacts.apis.io/rulebricks/packages/rulebricks-packages.yml
  title: ''
  type: SDKs
  url: packages/rulebricks-packages.yml
- group: build
  href: https://artifacts.apis.io/rulebricks/packages/rulebricks-packages.yml
  title: ''
  type: Packages
  url: packages/rulebricks-packages.yml
- group: auth
  href: https://artifacts.apis.io/rulebricks/authentication/rulebricks-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rulebricks-authentication.yml
- group: auth
  href: https://artifacts.apis.io/rulebricks/security/rulebricks-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/rulebricks-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/rulebricks/security/rulebricks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rulebricks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rulebricks.com/
- group: docs
  title: ''
  type: Documentation
  url: https://rulebricks.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://rulebricks.com/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://rulebricks.com/docs/getting-started/integration
- group: commercial
  title: ''
  type: Pricing
  url: https://rulebricks.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://rulebricks.com/auth/signup
- group: start
  title: ''
  type: Login
  url: https://rulebricks.com/auth/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rulebricks.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rulebricks.com/legal/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://rulebricks.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://rulebricks.com/rss.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rulebricks
- group: operate
  title: ''
  type: ChangeLog
  url: https://rulebricks.com/docs/changelog
- group: commercial
  title: ''
  type: ServiceLevelAgreement
  url: https://rulebricks.com/docs/security/service-level-agreement
- group: other
  title: ''
  type: Subprocessors
  url: https://rulebricks.com/docs/security/trust-portal
- group: other
  title: ''
  type: DataResidency
  url: https://rulebricks.com/docs/security/trust-portal
created: '2026-12-23'
description: 'Rulebricks is a business rules engine. Teams model business logic as visual decision tables (rules) and flows, publish each rule as an instantly updateable, low-latency HTTP API endpoint, and manage the decision lifecycle: testing, versioning, releases, impact analysis, decision logs and contexts. It runs as a managed cloud service or as a private deployment into a customer''s own Kubernetes cluster via Helm charts and a CLI, with SDKs for Python, TypeScript, Go, Java, C# and Ruby. Backed by Y Combinator.'
image: https://rulebricks.com/static/images/social.png
json_schemas:
- name: ContextBatchResponse
  property_count: 11
  slug: rulebricks-context-batch-response
- name: ExportManifestRequest
  property_count: 13
  slug: rulebricks-export-manifest-request
- name: ImportManifestRequest
  property_count: 8
  slug: rulebricks-import-manifest-request
- name: ImportManifestResponse
  property_count: 10
  slug: rulebricks-import-manifest-response
- name: RunTestsResponse
  property_count: 11
  slug: rulebricks-run-tests-response
- name: SyncValuesRequest
  property_count: 8
  slug: rulebricks-sync-values-request
jsonld:
- class_count: 99
  name: Rulebricks Context
  property_count: 305
  slug: rulebricks-context
layout: provider
modified: '2026-12-23'
name: Rulebricks
nav: Providers
network: true
overview: 'Rulebricks publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Assets API, Contexts API, Decisions API, and 7 more. Tagged areas include Company, Business Rules, Decision Engine, Decision Tables, and Rules Engine.


  The Rulebricks catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Rulebricks'' developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 37 more developer resources.'
plans:
- name: Rulebricks Plans Pricing
  plan_count: 4
  slug: rulebricks-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 3
  name: Rulebricks Rate Limits
  slug: rulebricks-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Rulebricks API Rules
  rule_count: 69
  severity_counts:
    error: 57
    hint: 0
    info: 3
    warn: 9
  slug: rulebricks-rules
score:
  band: exemplar
  composite: 75.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.19
      facet: regulatory
      mean: 15.1
      score: 29.7
      weight: 0.15
    - against: peer mean
      contribution: 6.51
      facet: upsert
      mean: 7.06
      score: 72.2
      weight: 0.1
    base: 66.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.37
  coverage:
    artifact_dirs: 29
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 81.5
    developer_ergonomics: 66.9
    discoverability: 73.2
    operational_transparency: 61.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 72.2
security:
- kind: authentication
  name: Rulebricks Authentication
  slug: rulebricks-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Rulebricks Domain Security
  slug: rulebricks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Rulebricks Trust Center
  slug: rulebricks-trust-center
  summary_line: SOC 2
skill_count: 6
skills:
- name: rulebricks-audit-decisions
  slug: rulebricks-audit-decisions
  url: https://artifacts.apis.io/rulebricks/skills/rulebricks-audit-decisions.md
- name: rulebricks-context-solve
  slug: rulebricks-context-solve
  url: https://artifacts.apis.io/rulebricks/skills/rulebricks-context-solve.md
- name: rulebricks-execute-a-flow
  slug: rulebricks-execute-a-flow
  url: https://artifacts.apis.io/rulebricks/skills/rulebricks-execute-a-flow.md
- name: rulebricks-manage-values
  slug: rulebricks-manage-values
  url: https://artifacts.apis.io/rulebricks/skills/rulebricks-manage-values.md
- name: rulebricks-solve-a-rule
  slug: rulebricks-solve-a-rule
  url: https://artifacts.apis.io/rulebricks/skills/rulebricks-solve-a-rule.md
- name: rulebricks-test-rules
  slug: rulebricks-test-rules
  url: https://artifacts.apis.io/rulebricks/skills/rulebricks-test-rules.md
slug: rulebricks
tags:
- Company
- Business Rules
- Decision Engine
- Decision Tables
- Rules Engine
- Workflow Automation
- Low-Code
- Artificial Intelligence
website: https://rulebricks.com/
---
