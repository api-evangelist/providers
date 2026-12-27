---
access_model:
  confidence: high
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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 64.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Routebase Agentic Access
  operation_count: 37
  slug: routebase-agentic-access
  summary_line: 37 operations · 15 acting
api_count: 1
apis:
- baseURL: https://api.routebase.dev
  baseurl_source: declared
  description: Read specifications and their versions, export them as OpenAPI, and record which version a deployment put into an environment.
  name: Routebase API Specs API
  phrasing_intents:
  - id: getApiSpecs
    intent: List a project's API specifications
    question: What specifications does my project have, and which is the latest published version?
  - id: exportApiSpec
    intent: Export a spec's working state
    question: Can I download the current draft of a spec as OpenAPI?
  - id: getSpecVersions
    intent: List a spec's versions
    question: Which versions exist for one of my specs?
  - id: exportSpecVersion
    intent: Export a published spec version
    question: How do I get a frozen, downloadable OpenAPI copy of a published spec version?
  - id: promoteSpecVersion
    intent: Pin a spec version to an environment
    question: How do I tell Routebase which spec version an environment now runs?
  phrasing_ops: 5
  slug: routebase-api-specs-api
- baseURL: https://api.routebase.dev
  baseurl_source: declared
  description: Run test suites from a pipeline and collect the result. These endpoints back the `routebase` CLI and the Routebase GitHub Action, and they are the ones a CI job calls directly.
  name: Routebase CI & Test Runs API
  phrasing_intents:
  - id: cliListEnvironments
    intent: List a project's test environments
    question: Which environments does a pipeline pick variables from when running tests?
  - id: cliRunTestSuite
    intent: Run a test suite and wait for the result
    question: How do I run a test suite and get the result in one call?
  - id: cliDownloadReport
    intent: Download a finished test run's report
    question: How do I download the report of a test run that has already finished?
  - id: cliGetRunStatus
    intent: Check the progress of a test run
    question: How far along is a test run that is still in progress?
  - id: cliListSuites
    intent: List a project's test suites
    question: What test suites are available in a project?
  - id: getTestSuites
    intent: List a project's test suites (scoped path)
    question: Which test suites does the scoped path version of the suites list return?
  - id: executeTestSuite
    intent: Run a test suite
    question: How do I run a whole test suite with its variables carried between cases?
  phrasing_ops: 7
  slug: routebase-ci-test-runs-api
- baseURL: https://api.routebase.dev
  baseurl_source: declared
  description: Keep documentation pages in your own repository and push them into Routebase from a pipeline. These endpoints back `routebase docs push` and `routebase docs pull`.
  name: Routebase Docs as Code API
  phrasing_intents:
  - id: getDocumentations
    intent: List a documentation version
    question: Which documentation versions exist for a project?
  - id: createDocFolder
    intent: Create a folder in a documentation version
    question: How do I add a new folder to a docs version in Routebase?
  - id: createDocPage
    intent: Create a page in a documentation version
    question: How do I add a new page to a docs version?
  - id: getDocPageDetail
    intent: Read one page with its Markdown content
    question: What is the Markdown content of a single docs page?
  - id: updateDocPage
    intent: Replace a page's title and Markdown
    question: How do I push a Markdown file from my repo into an existing docs page?
  - id: getDocTree
    intent: Get the full page tree of a version
    question: What does a whole documentation version look like as a hierarchy?
  - id: reorderTreeItems
    intent: Reorder the items under one folder
    question: How do I change the order of pages and folders under one parent?
  phrasing_ops: 7
  slug: routebase-docs-as-code-api
- baseURL: https://api.routebase.dev
  baseurl_source: declared
  description: SCIM 2.0 user and group provisioning, as consumed by Okta, Microsoft Entra ID and other identity providers. Available on plans that include SSO.
  name: Routebase SCIM API
  phrasing_intents:
  - id: scimListGroups
    intent: List provisioned groups
    question: Which Routebase teams exist as provisioned groups?
  - id: scimCreateGroup
    intent: Provision a group
    question: How do I create a group and add its members in one call?
  - id: scimGetGroup
    intent: Get a provisioned group
    question: What members belong to a provisioned group?
  - id: scimPatchGroup
    intent: Add or remove members from a group
    question: How does an identity provider add a member to a provisioned group?
  - id: scimDeleteGroup
    intent: Deprovision a group
    question: How do I remove a provisioned group?
  - id: scimResourceTypes
    intent: List supported SCIM resource types
    question: Which SCIM resource types does this service support?
  - id: scimSchemas
    intent: List supported SCIM schemas
    question: Which SCIM schemas back the User and Group resources?
  - id: scimServiceProviderConfig
    intent: Get the SCIM service provider config
    question: What operations does the SCIM service support?
  phrasing_ops: 14
  slug: routebase-scim-api
- baseURL: https://api.routebase.dev
  baseurl_source: declared
  description: Start an OWASP scan, poll it to completion, and read the findings. The SARIF export feeds GitHub code scanning and comparable tools.
  name: Routebase Security API
  phrasing_intents:
  - id: getSecurityFindings
    intent: List a project's security findings
    question: What security findings are open on my project?
  - id: exportSecurityFindingsSarif
    intent: Export findings as SARIF
    question: How do I get security findings as SARIF so my CI can upload them?
  - id: enqueueScanRun
    intent: Start a security scan
    question: How do I queue a security scan for a project?
  - id: getScanRunById
    intent: Check the status of a security scan run
    question: How far has a particular scan run progressed?
  phrasing_ops: 4
  slug: routebase-security-api
artifact_total: 48
asyncapis:
- description: AsyncAPI generated by API Evangelist from the documented Routebase webhook surface (https://docs.routebase.dev/webhooks/). Routebase POSTs signed JSON events to a customer-configured receiver endpoint
  name: Routebase Webhooks
  slug: routebase-webhooks-asyncapi
- description: ''
  name: Routebase Webhooks Catalog
  slug: routebase-webhooks-catalog
common:
- group: design
  href: https://artifacts.apis.io/routebase/rules/routebase-provider-rules.yaml
  title: Provider-published copy (first-party)
  type: SpectralRules
  url: rules/routebase-provider-rules.yaml
- group: design
  href: https://artifacts.apis.io/routebase/vocabulary/routebase-provider-vocabulary.yaml
  title: Provider-published copy (first-party)
  type: Vocabulary
  url: vocabulary/routebase-provider-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/routebase/conformance/routebase-provider-conformance.yaml
  title: Provider-published copy (first-party)
  type: Conformance
  url: conformance/routebase-provider-conformance.yaml
- group: other
  href: https://artifacts.apis.io/routebase/overlays/routebase-provider-overlay.yaml
  title: Provider-published copy (first-party)
  type: Overlay
  url: overlays/routebase-provider-overlay.yaml
- group: design
  title: ''
  type: Vocabulary
  url: https://docs.routebase.dev/governance/vocabulary.yaml
- group: operate
  title: ''
  type: RateLimits
  url: https://docs.routebase.dev/governance/rate-limits.yaml
- group: commercial
  title: ''
  type: Plans
  url: https://docs.routebase.dev/governance/plans.json
- group: design
  title: ''
  type: Conformance
  url: https://docs.routebase.dev/governance/conformance.yaml
- group: other
  title: ''
  type: Overlay
  url: https://docs.routebase.dev/api/routebase-public-api/overlay.yaml
- group: other
  title: ''
  type: ContentSignal
  url: https://docs.routebase.dev/robots.txt
- group: design
  title: ''
  type: Webhooks
  url: https://docs.routebase.dev/webhooks/
- group: build
  title: ''
  type: Examples
  url: https://docs.routebase.dev/api/routebase-public-api/
- group: other
  title: ''
  type: DataResidency
  url: https://routebase.dev/data-residency/
- group: auth
  title: ''
  type: SecurityTxt
  url: https://routebase.dev/.well-known/security.txt
- group: auth
  title: ''
  type: VulnerabilityDisclosure
  url: https://routebase.dev/.well-known/security.txt
- group: auth
  title: ''
  type: Security
  url: https://routebase.dev/.well-known/security.txt
- group: operate
  title: ''
  type: RateLimits
  url: https://docs.routebase.dev/rate-limits/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.routebase.dev/api-deprecation-policy/
- group: auth
  title: ''
  type: Authentication
  url: https://docs.routebase.dev/api-keys/
- group: build
  title: ''
  type: CLI
  url: https://docs.routebase.dev/cli-overview/
- group: commercial
  href: https://artifacts.apis.io/routebase/finops/routebase-finops.yml
  title: ''
  type: FinOps
  url: finops/routebase-finops.yml
- group: design
  href: https://artifacts.apis.io/routebase/json-ld/routebase-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/routebase-context.jsonld
- group: design
  href: https://artifacts.apis.io/routebase/asyncapi/routebase-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/routebase-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/routebase/conventions/routebase-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/routebase-conventions.yml
- group: operate
  href: https://artifacts.apis.io/routebase/lifecycle/routebase-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/routebase-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/routebase/llms/routebase-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/routebase-llms.txt
- group: other
  href: https://artifacts.apis.io/routebase/hosts/routebase-hosts.yml
  title: ''
  type: Hosts
  url: hosts/routebase-hosts.yml
- group: build
  href: https://artifacts.apis.io/routebase/integrations/routebase-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/routebase-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/routebase/vendors/routebase-vendors.yml
  title: ''
  type: Vendors
  url: vendors/routebase-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/routebase/plans/routebase-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/routebase-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/routebase/capabilities/routebase-capability-edges.yml
  title: Routebase Business Capability Map
  type: CapabilityMap
  url: capabilities/routebase-capability-edges.yml
- group: agent
  title: ''
  type: MCPServer
  url: https://mcp.routebase.dev
- group: build
  href: https://artifacts.apis.io/routebase/mcp/routebase-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/routebase-tool-crosswalk.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.routebase.dev
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.routebase.dev/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://routebase.dev/support/
- group: company
  title: ''
  type: Blog
  url: https://routebase.dev/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://routebase.dev/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.routebase.dev/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://routebase.dev/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://routebase.dev/privacy/
- group: build
  href: https://artifacts.apis.io/routebase/packages/routebase-packages.yml
  title: ''
  type: Packages
  url: packages/routebase-packages.yml
- group: build
  href: https://artifacts.apis.io/routebase/packages/routebase-packages.yml
  title: ''
  type: SDKs
  url: packages/routebase-packages.yml
- group: build
  href: https://artifacts.apis.io/routebase/cli/routebase-cli.yml
  title: ''
  type: CLI
  url: cli/routebase-cli.yml
- group: auth
  href: https://artifacts.apis.io/routebase/scopes/routebase-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/routebase-scopes.yml
- group: design
  href: https://artifacts.apis.io/routebase/conventions/routebase-conventions.yml
  title: ''
  type: Conventions
  url: conventions/routebase-conventions.yml
- group: design
  href: https://artifacts.apis.io/routebase/errors/routebase-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/routebase-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/routebase/rate-limits/routebase-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/routebase-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/routebase/lifecycle/routebase-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/routebase-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/routebase/changelog/routebase-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/routebase-changelog.yml
- group: design
  href: https://artifacts.apis.io/routebase/data-model/routebase-data-model.yml
  title: ''
  type: DataModel
  url: data-model/routebase-data-model.yml
- group: start
  href: https://artifacts.apis.io/routebase/sandbox/routebase-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/routebase-sandbox.yml
- group: docs
  href: https://artifacts.apis.io/routebase/asyncapi/routebase-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/routebase-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/routebase/asyncapi/routebase-webhooks-catalog.yml
  title: ''
  type: Webhooks
  url: asyncapi/routebase-webhooks-catalog.yml
- group: agent
  href: https://artifacts.apis.io/routebase/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/routebase/well-known/routebase-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/routebase-well-known.yml
- group: auth
  href: https://artifacts.apis.io/routebase/well-known/routebase-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/routebase-security.txt
- group: agent
  href: https://artifacts.apis.io/routebase/agentic-access/routebase-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/routebase-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/routebase/security/routebase-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/routebase-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/routebase/well-known/routebase-security.txt
  title: ''
  type: Security
  url: well-known/routebase-security.txt
- group: auth
  href: https://artifacts.apis.io/routebase/security/routebase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/routebase-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/routebase/authentication/routebase-authentication.yml
  title: ''
  type: Authentication
  url: authentication/routebase-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://routebase.dev
- group: commercial
  href: https://artifacts.apis.io/routebase/terms/routebase-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/routebase-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/routebase/privacy/routebase-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/routebase-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/routebase/eligibility/routebase-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/routebase-eligibility.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.routebase.dev/getting-started/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.routebase.dev/api/routebase-public-api/
- group: build
  title: ''
  type: Postman
  url: https://docs.routebase.dev/api/routebase-public-api/postman_collection.json
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/routebase-dev
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.routebase.dev/release-notes/
- group: other
  title: ''
  type: APICatalog
  url: https://docs.routebase.dev/.well-known/api-catalog
- group: design
  title: ''
  type: SpectralRules
  url: https://docs.routebase.dev/governance/ruleset.yaml
created: '2026-09-11'
description: Routebase is an API lifecycle platform that keeps API documentation, mock servers and contract tests in sync with one living OpenAPI specification, so teams design, mock, test (including OWASP API Top 10 scanning), document and monitor their APIs from a single source. Its public REST API covers specs and push proposals, CI test runs, docs-as-code, SCIM provisioning and security scans, and a remote MCP server gives CI pipelines and AI agents the same access under the same permissions. The provider publishes its own APIs.json index at https://docs.routebase.dev/apis.yml.
finops:
- has_sources: true
  method: derived
  name: Routebase Finops
  primary_unit: user/month, billed annually
  service_category: ''
  slug: routebase-finops
  template: false
image: https://routebase.dev/icon.png
json_schemas:
- name: BranchPushProposalRequest
  property_count: 5
  slug: routebase-branch-push-proposal-request
- name: CliRunRequest
  property_count: 9
  slug: routebase-cli-run-request
- name: CliRunResponse
  property_count: 11
  slug: routebase-cli-run-response
- name: CliRunStatus
  property_count: 9
  slug: routebase-cli-run-status
- name: CreateDocFolderRequest
  property_count: 6
  slug: routebase-create-doc-folder-request
- name: CreateDocFolderResult
  property_count: 2
  slug: routebase-create-doc-folder-result
- name: CreateDocPageRequest
  property_count: 7
  slug: routebase-create-doc-page-request
- name: DocPageDetail
  property_count: 11
  slug: routebase-doc-page-detail
- name: Environment
  property_count: 10
  slug: routebase-environment
- name: ExecuteTestSuiteRequest
  property_count: 9
  slug: routebase-execute-test-suite-request
- name: PreviewSpecDraftPushRequest
  property_count: 4
  slug: routebase-preview-spec-draft-push-request
- name: PromotionResult
  property_count: 9
  slug: routebase-promotion-result
- name: PushSpecDraftRequest
  property_count: 8
  slug: routebase-push-spec-draft-request
- name: ReorderTreeItemsRequest
  property_count: 2
  slug: routebase-reorder-tree-items-request
- name: ScanRun
  property_count: 17
  slug: routebase-scan-run
- name: ScimGroupListResponse
  property_count: 5
  slug: routebase-scim-group-list-response
- name: ScimGroupResource
  property_count: 6
  slug: routebase-scim-group-resource
- name: ScimPatchRequest
  property_count: 2
  slug: routebase-scim-patch-request
- name: ScimUserListResponse
  property_count: 5
  slug: routebase-scim-user-list-response
- name: ScimUserResource
  property_count: 8
  slug: routebase-scim-user-resource
- name: SecurityFindingList
  property_count: 5
  slug: routebase-security-finding-list
- name: SpecDraftPushProposal
  property_count: 14
  slug: routebase-spec-draft-push-proposal
- name: SpecDraftPushResult
  property_count: 13
  slug: routebase-spec-draft-push-result
- name: TestSuiteExecutionResult
  property_count: 14
  slug: routebase-test-suite-execution-result
- name: UpdateDocPageRequest
  property_count: 6
  slug: routebase-update-doc-page-request
jsonld:
- class_count: 83
  name: Routebase Context
  property_count: 297
  slug: routebase-context
layout: provider
mcp_servers:
- description: ''
  name: Routebase MCP Server
  slug: https-mcp-routebase-dev
modified: '2026-12-06'
name: Routebase
nav: Providers
network: true
overview: 'Routebase publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including API Specs API, CI & Test Runs API, Docs as Code API, and 2 more. Tagged areas include API lifecycle management, API Design, OpenAPI, API Documentation, and API Testing.


  The Routebase catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Routebase''s developer surface includes code examples, authentication, CLI, getting-started guide, support, engineering blog, pricing, and 66 more developer resources.'
plans:
- name: Routebase Plans Pricing
  plan_count: 7
  slug: routebase-plans-pricing
- name: Routebase Price Estimates
  plan_count: 0
  slug: routebase-price-estimates
random_paper: 10
rate_limits:
- limit_count: 3
  name: Routebase Rate Limits
  slug: routebase-rate-limits
rules:
- authorship: provider
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: Routebase — provider rules
  rule_count: 23
  severity_counts:
    error: 10
    hint: 0
    info: 13
    warn: 26
  slug: routebase-provider-rules
scopes:
- name: Routebase Scopes
  scope_count: 42
  slug: routebase-scopes
  summary_line: 42 scopes
score:
  band: exemplar
  composite: 88.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.65
      facet: regulatory
      mean: 15.1
      score: 46.1
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 82.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 88.03
  coverage:
    artifact_dirs: 46
    catalog_earned: 111.0
    catalog_earned_first_party: 47.0
    catalog_gap: 4.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 100.0
    contract_quality: 87.2
    developer_ergonomics: 85.5
    discoverability: 91.7
    operational_transparency: 71.4
  previous_composite: 88.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 46.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/routebase/routebase-2026-10-11T125425.png
security:
- kind: authentication
  name: Routebase Authentication
  slug: routebase-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Routebase Domain Security
  slug: routebase-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Routebase Vulnerability Disclosure
  slug: routebase-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: promote-an-openapi-spec-version-into-an-environment
  slug: routebase-promote-spec-version
  url: https://artifacts.apis.io/routebase/skills/routebase-promote-spec-version.md
- name: provision-users-and-groups-via-scim-2-0
  slug: routebase-provision-scim-users
  url: https://artifacts.apis.io/routebase/skills/routebase-provision-scim-users.md
- name: run-an-owasp-security-scan-and-export-findings-as-sarif
  slug: routebase-run-security-scan
  url: https://artifacts.apis.io/routebase/skills/routebase-run-security-scan.md
- name: run-a-routebase-test-suite-in-ci-and-gate-the-build
  slug: routebase-run-tests-in-ci
  url: https://artifacts.apis.io/routebase/skills/routebase-run-tests-in-ci.md
slug: routebase
tags:
- API lifecycle management
- API Design
- OpenAPI
- API Documentation
- API Testing
- API Mocking
- API Monitoring
- API Security
- MCP
- AI Agents
- Developer Tools
- CI/CD
- REST
- OAuth 2.1
- SCIM
- Streamable HTTP
website: https://routebase.dev
---
