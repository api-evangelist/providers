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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 67
  human_in_the_loop: 0
  name: Fleet Agentic Access
  operation_count: 139
  slug: fleetai-com-agentic-access
  summary_line: 139 operations · 67 acting
api_count: 2
apis:
- baseURL: https://orchestrator.fleetai.com
  baseurl_source: declared
  description: The account API from Fleet — 2 operation(s) for account.
  name: Fleet Account API
  slug: fleetai-com-account-api
- baseURL: https://orchestrator.fleetai.com
  baseurl_source: declared
  description: The browsers API from Fleet — 3 operation(s) for browsers.
  name: Fleet Browsers API
  slug: fleetai-com-browsers-api
- baseURL: https://orchestrator.fleetai.com
  baseurl_source: declared
  description: The cost-attribution API from Fleet — 1 operation(s) for cost-attribution.
  name: Fleet Cost Attribution API
  slug: fleetai-com-cost-attribution-api
- baseURL: https://orchestrator.fleetai.com
  baseurl_source: declared
  description: The instances API from Fleet — 13 operation(s) for instances.
  name: Fleet Instances API
  slug: fleetai-com-instances-api
- baseURL: https://orchestrator.fleetai.com
  baseurl_source: declared
  description: The jobs API from Fleet — 20 operation(s) for jobs.
  name: Fleet Jobs API
  slug: fleetai-com-jobs-api
- baseURL: https://orchestrator.fleetai.com
  baseurl_source: declared
  description: The matg API from Fleet — 18 operation(s) for matg.
  name: Fleet Matg API
  slug: fleetai-com-matg-api
- baseURL: https://orchestrator.fleetai.com
  baseurl_source: declared
  description: The provenance-audits API from Fleet — 2 operation(s) for provenance-audits.
  name: Fleet Provenance Audits API
  slug: fleetai-com-provenance-audits-api
- baseURL: https://orchestrator.fleetai.com
  baseurl_source: declared
  description: The seed-gen API from Fleet — 16 operation(s) for seed-gen.
  name: Fleet Seed Gen API
  slug: fleetai-com-seed-gen-api
- baseURL: https://orchestrator.fleetai.com
  baseurl_source: declared
  description: The seeds API from Fleet — 1 operation(s) for seeds.
  name: Fleet Seeds API
  slug: fleetai-com-seeds-api
- baseURL: https://orchestrator.fleetai.com
  baseurl_source: declared
  description: The sessions API from Fleet — 4 operation(s) for sessions.
  name: Fleet Sessions API
  slug: fleetai-com-sessions-api
- baseURL: https://orchestrator.fleetai.com
  baseurl_source: declared
  description: The task-groups API from Fleet — 2 operation(s) for task-groups.
  name: Fleet Task Groups API
  slug: fleetai-com-task-groups-api
- baseURL: https://orchestrator.fleetai.com
  baseurl_source: declared
  description: The tasks API from Fleet — 31 operation(s) for tasks.
  name: Fleet Tasks API
  slug: fleetai-com-tasks-api
- baseURL: https://orchestrator.fleetai.com
  baseurl_source: declared
  description: The verifiers API from Fleet — 9 operation(s) for verifiers.
  name: Fleet Verifiers API
  slug: fleetai-com-verifiers-api
artifact_total: 60
common:
- group: other
  href: https://artifacts.apis.io/fleetai-com/capabilities/fleetai-com-capability-edges.yml
  title: Fleet Business Capability Map
  type: CapabilityMap
  url: capabilities/fleetai-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fleetai-com/agentic-access/fleetai-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fleetai-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/fleetai-com/rules/fleetai-com-rules.yml
  title: ''
  type: Spectral
  url: rules/fleetai-com-rules.yml
- group: design
  href: https://artifacts.apis.io/fleetai-com/json-ld/fleetai-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fleetai-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/fleetai-com/vocabulary/fleetai-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fleetai-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fleetai-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fleetai-com/data-model/fleetai-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fleetai-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/fleetai-com/cli/fleetai-com-cli.yml
  title: ''
  type: CLI
  url: cli/fleetai-com-cli.yml
- group: design
  href: https://artifacts.apis.io/fleetai-com/conventions/fleetai-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/fleetai-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/fleetai-com/conventions/fleetai-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fleetai-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/fleetai-com/security/fleetai-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/fleetai-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/fleetai-com/lifecycle/fleetai-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fleetai-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fleetai-com/errors/fleetai-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fleetai-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fleetai-com/conformance/fleetai-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fleetai-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/fleetai-com/overlays/fleetai-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fleetai-com-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/fleetai-com/mcp/fleetai-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/fleetai-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/fleetai-com/mcp/fleetai-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fleetai-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/fleetai-com/well-known/fleetai-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fleetai-com-security.txt
- group: auth
  href: https://artifacts.apis.io/fleetai-com/well-known/fleetai-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fleetai-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/fleetai-com/well-known/fleetai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fleetai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/fleetai-com/hosts/fleetai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fleetai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fleetai-com/vendors/fleetai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fleetai-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/fleetai-com/packages/fleetai-com-packages.yml
  title: ''
  type: SDKs
  url: packages/fleetai-com-packages.yml
- group: build
  href: https://artifacts.apis.io/fleetai-com/packages/fleetai-com-packages.yml
  title: ''
  type: Packages
  url: packages/fleetai-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/fleetai-com/authentication/fleetai-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fleetai-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fleetai-com/security/fleetai-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fleetai-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fleetai-com/security/fleetai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fleetai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fleetai.com/
- group: company
  title: ''
  type: About
  url: https://fleetai.com/about
- group: company
  title: ''
  type: Careers
  url: https://fleetai.com/careers
- group: start
  title: ''
  type: Login
  url: https://app.fleetai.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fleetai.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://security.fleetai.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fleet-ai
- group: other
  title: ''
  type: X
  url: https://x.com/fleet_ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fleet-so/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fleetai.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fleetai.com/privacy
- group: other
  title: ''
  type: CookiePolicy
  url: https://fleetai.com/cookies
- group: commercial
  href: https://artifacts.apis.io/fleetai-com/terms/fleetai-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fleetai-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fleetai-com/privacy/fleetai-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fleetai-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fleetai-com/eligibility/fleetai-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fleetai-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fleetai-com/ai-preferences/fleetai-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fleetai-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fleetai-com/data-license/fleetai-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fleetai-com-data-license.yml
created: '2026-10-27'
description: 'Fleet (Fleet AI, Inc.) is an applied research lab that builds environments: diverse, high-fidelity simulated training gyms that model real-world work so AI agents can practice tasks while humans provide supervision. It works with frontier labs, hyperscalers and enterprises on evals and environments for agents, and is backed by Sequoia Capital, Menlo Ventures and SV Angel. Its public site lists no public API; its documentation host (docs.fleetai.com) redirects to a login page.'
image: https://fleetai.com/images/OG-Image.jpg
json_schemas:
- name: AccountResponse
  property_count: 7
  slug: fleetai-com-account-response
- name: APIKeyIdentity
  property_count: 2
  slug: fleetai-com-apikey-identity
- name: ArtifactOut
  property_count: 10
  slug: fleetai-com-artifact-out
- name: AttachmentListResponse
  property_count: 1
  slug: fleetai-com-attachment-list-response
- name: AuditList
  property_count: 1
  slug: fleetai-com-audit-list
- name: AuditReceipt
  property_count: 9
  slug: fleetai-com-audit-receipt
- name: BrowserMcpToolsResource
  property_count: 4
  slug: fleetai-com-browser-mcp-tools-resource
- name: BrowserResource
  property_count: 14
  slug: fleetai-com-browser-resource
- name: CounselDeskTaskQAStateResponse
  property_count: 20
  slug: fleetai-com-counsel-desk-task-qastate-response
- name: InstanceRequest
  property_count: 38
  slug: fleetai-com-instance-request
- name: InstanceResponse
  property_count: 36
  slug: fleetai-com-instance-response
- name: JobCreateRequestPayload
  property_count: 85
  slug: fleetai-com-job-create-request-payload
- name: NetworkNdjsonReplayRequest
  property_count: 2
  slug: fleetai-com-network-ndjson-replay-request
- name: NetworkNdjsonReplayResponse
  property_count: 19
  slug: fleetai-com-network-ndjson-replay-response
- name: PreflightRequest
  property_count: 1
  slug: fleetai-com-preflight-request
- name: PublicBrowserCreateRequest
  property_count: 6
  slug: fleetai-com-public-browser-create-request
- name: ResumeRequest
  property_count: 9
  slug: fleetai-com-resume-request
- name: RetryRequest
  property_count: 3
  slug: fleetai-com-retry-request
- name: RunRequest
  property_count: 11
  slug: fleetai-com-run-request
- name: SalesProductOptionsResponse
  property_count: 1
  slug: fleetai-com-sales-product-options-response
- name: SeedDownloadURLResponse
  property_count: 6
  slug: fleetai-com-seed-download-urlresponse
- name: SeedGenCandidateDetail
  property_count: 17
  slug: fleetai-com-seed-gen-candidate-detail
- name: SeedGenReview
  property_count: 4
  slug: fleetai-com-seed-gen-review
- name: SeedGenRunDetail
  property_count: 14
  slug: fleetai-com-seed-gen-run-detail
- name: SeedGenSeedView
  property_count: 7
  slug: fleetai-com-seed-gen-seed-view
- name: SeedGenTableRows
  property_count: 7
  slug: fleetai-com-seed-gen-table-rows
- name: SessionGradingResponse
  property_count: 1
  slug: fleetai-com-session-grading-response
- name: SessionReferenceTracesResponse
  property_count: 9
  slug: fleetai-com-session-reference-traces-response
- name: StuckCancellationRequest
  property_count: 1
  slug: fleetai-com-stuck-cancellation-request
- name: TaskGroupCreateRequest
  property_count: 4
  slug: fleetai-com-task-group-create-request
- name: TaskGroupResponse
  property_count: 11
  slug: fleetai-com-task-group-response
- name: TaskRequest
  property_count: 23
  slug: fleetai-com-task-request
- name: UploadAudit
  property_count: 2
  slug: fleetai-com-upload-audit
- name: VerifiersExecuteRequest
  property_count: 29
  slug: fleetai-com-verifiers-execute-request
jsonld:
- class_count: 120
  name: Fleetai Com Context
  property_count: 424
  slug: fleetai-com-context
layout: provider
mcp_servers:
- description: 'Fleet''s official fleet-python SDK (PyPI fleet-python 0.2.133, Apache-2.0, repository github.com/fleet-ai/fleet-sdk) ships a local stdio MCP server, FastMCP("fleetcode"), exposed as the console script '
  name: FleetCode MCP server (Fleet)
  slug: fleetcode-mcp-server-fleet
modified: '2026-10-27'
name: Fleet
nav: Providers
network: true
overview: 'Fleet publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Account API, Browsers API, Cost Attribution API, and 10 more. Tagged areas include Company, Artificial Intelligence, AI Agents, Reinforcement Learning Environments, and Evaluation.


  The Fleet catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fleet''s developer surface includes CLI, authentication, and 42 more developer resources.'
plans:
- name: Fleet Plans Pricing
  plan_count: 0
  slug: fleetai-com-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: Fleet Rate Limits
  slug: fleetai-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Fleet API Rules
  rule_count: 12
  severity_counts:
    error: 9
    hint: 0
    info: 2
    warn: 1
  slug: fleetai-com-rules
score:
  band: developing
  composite: 47.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.91
      facet: regulatory
      mean: 15.1
      score: 27.8
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 45.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.67
  coverage:
    artifact_dirs: 38
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 69.4
    developer_ergonomics: 29.7
    discoverability: 75.0
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/fleetai-com/fleetai-com-2026-11-03T132130.png
security:
- kind: authentication
  name: Fleet Authentication
  slug: fleetai-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Fleet Domain Security
  slug: fleetai-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Fleet Vulnerability Disclosure
  slug: fleetai-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: fleetai-com-author-tasks-in-a-project
  slug: fleetai-com-author-tasks-in-a-project
  url: https://artifacts.apis.io/fleetai-com/skills/fleetai-com-author-tasks-in-a-project.md
- name: fleetai-com-execute-a-verifier
  slug: fleetai-com-execute-a-verifier
  url: https://artifacts.apis.io/fleetai-com/skills/fleetai-com-execute-a-verifier.md
- name: fleetai-com-launch-and-monitor-a-job
  slug: fleetai-com-launch-and-monitor-a-job
  url: https://artifacts.apis.io/fleetai-com/skills/fleetai-com-launch-and-monitor-a-job.md
- name: fleetai-com-provision-an-environment-instance
  slug: fleetai-com-provision-an-environment-instance
  url: https://artifacts.apis.io/fleetai-com/skills/fleetai-com-provision-an-environment-instance.md
slug: fleetai-com
tags:
- Company
- Artificial Intelligence
- AI Agents
- Reinforcement Learning Environments
- Evaluation
- Simulation
- Training Data
website: https://fleetai.com/
---
