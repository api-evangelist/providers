---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 29.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Hacktron Agentic Access
  operation_count: 19
  slug: hacktron-agentic-access
  summary_line: 19 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.hacktron.ai/v1
  baseurl_source: declared
  description: The REST API - Cost Estimations API from Hacktron — 2 operation(s) for rest api - cost estimations.
  name: Hacktron REST API - Cost Estimations API
  phrasing_intents:
  - id: RestCostEstimationController_create
    intent: Estimate the cost of repos
    question: How do I estimate the cost of a set of repos?
  - id: RestCostEstimationController_list
    intent: List cost estimations
    question: Which cost estimations have I run?
  - id: RestCostEstimationController_findOne
    intent: Get a cost estimation
    question: What did a specific cost estimation find?
  phrasing_ops: 3
  slug: hacktron-rest-api-cost-estimations-api
- baseURL: https://api.hacktron.ai/v1
  baseurl_source: declared
  description: The REST API - Findings API from Hacktron — 4 operation(s) for rest api - findings.
  name: Hacktron REST API - Findings API
  phrasing_intents:
  - id: RestFindingController_list
    intent: List findings
    question: Which findings are open and high severity?
  - id: RestFindingController_exportFindings
    intent: Export findings
    question: Can I export findings as CSV or SARIF?
  - id: RestFindingController_update
    intent: Update a finding
    question: Can I close a finding or change its severity?
  - id: RestFindingController_getById
    intent: Get a finding
    question: What details are stored for one finding?
  - id: RestFindingController_addComment
    intent: Comment on a finding
    question: Can I add a comment to a finding?
  phrasing_ops: 5
  slug: hacktron-rest-api-findings-api
- baseURL: https://api.hacktron.ai/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The REST API - HFW API from Hacktron — 4 operation(s) for rest api - hfw.
  name: Hacktron REST API - HFW API
  phrasing_intents:
  - id: RestHfwController_getBatchVerdicts
    intent: Get fast verdicts for several packages
    question: How do I get fast dependency verdicts for a batch of packages in one call?
  - id: RestHfwController_getOsvFeed
    intent: List known-malware feed entries
    question: Which known-malware feed entries are in the OSV feed?
  - id: RestHfwController_getPackageVerdict
    intent: Get a fast verdict for a package
    question: How do I get a fast verdict for a single package version?
  - id: RestHfwController_getScopedNpmPackageVerdict
    intent: Get a fast verdict on a scoped npm package
    question: Is this scoped npm package safe according to HFW?
  phrasing_ops: 4
  slug: hacktron-rest-api-hfw-api
- baseURL: https://api.hacktron.ai/v1
  baseurl_source: declared
  description: The REST API - Repos API from Hacktron — 1 operation(s) for rest api - repos.
  name: Hacktron REST API - Repos API
  phrasing_intents:
  - id: RestRepoController_list
    intent: List connected repositories
    question: Which repositories are connected to Hacktron across my providers?
  phrasing_ops: 1
  slug: hacktron-rest-api-repos-api
- baseURL: https://api.hacktron.ai/v1
  baseurl_source: declared
  description: The REST API - Scans API from Hacktron — 5 operation(s) for rest api - scans.
  name: Hacktron REST API - Scans API
  phrasing_intents:
  - id: RestScanController_create
    intent: Trigger a pentest scan
    question: How do I start a pentest scan on my repos?
  - id: RestScanController_list
    intent: List pentest scans
    question: Which pentest scans have I run?
  - id: RestScanController_getStatus
    intent: Get a pentest scan's status
    question: Is my pentest scan finished yet?
  - id: RestScanController_exportFindings
    intent: Export a pentest scan's findings
    question: How do I download the findings from a pentest scan?
  - id: RestScanController_listScanFindings
    intent: List findings from a pentest scan
    question: What vulnerabilities did a pentest scan find?
  - id: RestScanController_getById
    intent: Get a pentest scan
    question: How do I look up one pentest scan by its UUID?
  phrasing_ops: 6
  slug: hacktron-rest-api-scans-api
artifact_total: 26
common:
- group: other
  href: https://artifacts.apis.io/hacktron/capabilities/hacktron-capability-edges.yml
  title: Hacktron Business Capability Map
  type: CapabilityMap
  url: capabilities/hacktron-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/hacktron/agentic-access/hacktron-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hacktron-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/hacktron/rate-limits/hacktron-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hacktron-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/hacktron/rules/hacktron-rules.yml
  title: ''
  type: Spectral
  url: rules/hacktron-rules.yml
- group: design
  href: https://artifacts.apis.io/hacktron/json-ld/hacktron-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hacktron-context.jsonld
- group: design
  href: https://artifacts.apis.io/hacktron/vocabulary/hacktron-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hacktron-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hacktron/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hacktron/data-model/hacktron-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hacktron-data-model.yml
- group: operate
  href: https://artifacts.apis.io/hacktron/changelog/hacktron-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hacktron-changelog.yml
- group: design
  href: https://artifacts.apis.io/hacktron/conventions/hacktron-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hacktron-conventions.yml
- group: auth
  href: https://artifacts.apis.io/hacktron/authentication/hacktron-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hacktron-authentication.yml
- group: design
  href: https://artifacts.apis.io/hacktron/errors/hacktron-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hacktron-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hacktron/conformance/hacktron-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hacktron-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hacktron/llms/hacktron-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hacktron-llms.txt
- group: other
  href: https://artifacts.apis.io/hacktron/a2a/hacktron-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/hacktron-a2a.yml
- group: auth
  href: https://artifacts.apis.io/hacktron/well-known/hacktron-trust-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hacktron-trust-security.txt
- group: auth
  href: https://artifacts.apis.io/hacktron/well-known/hacktron-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hacktron-status-security.txt
- group: auth
  href: https://artifacts.apis.io/hacktron/well-known/hacktron-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hacktron-security.txt
- group: auth
  href: https://artifacts.apis.io/hacktron/well-known/hacktron-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hacktron-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/hacktron/well-known/hacktron-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hacktron-api-security.txt
- group: agent
  href: https://artifacts.apis.io/hacktron/well-known/hacktron-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hacktron-well-known.yml
- group: other
  href: https://artifacts.apis.io/hacktron/hosts/hacktron-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hacktron-hosts.yml
- group: other
  href: https://artifacts.apis.io/hacktron/vendors/hacktron-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hacktron-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.hacktron.ai/tags/security
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.hacktron.ai/code-review/setup
- group: docs
  title: ''
  type: APIReference
  url: https://docs.hacktron.ai/llms.txt
- group: auth
  href: https://artifacts.apis.io/hacktron/security/hacktron-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hacktron-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hacktron/security/hacktron-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hacktron-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hacktron.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hacktron.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.hacktron.ai/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.hacktron.ai/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hacktronai
- group: other
  title: ''
  type: Leadership
  url: https://www.hacktron.ai/team
- group: company
  title: ''
  type: Newsroom
  url: https://www.hacktron.ai/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.hacktron.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hacktron.ai/terms-of-service
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.hacktron.ai
- group: commercial
  href: https://artifacts.apis.io/hacktron/terms/hacktron-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hacktron-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hacktron/compliance/hacktron-compliance.yml
  title: ''
  type: Attestations
  url: compliance/hacktron-compliance.yml
- group: other
  href: https://artifacts.apis.io/hacktron/eligibility/hacktron-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hacktron-eligibility.yml
created: '2026-10-29'
description: Hacktron is an AI-powered automation platform that enables enterprises to integrate, orchestrate, and monitor their digital workflows across cloud services and on‑premises systems. The company provides a unified dashboard, extensive developer documentation, and a robust API suite covering data ingestion, device management, and analytics. Backed by crane-venture-partners, Hacktron serves customers in manufacturing, logistics, and IoT sectors, offering scalable solutions with strong security and compliance features.
image: https://www.hacktron.ai/static/og/home.png
json_schemas:
- name: CostEstimationResponseDto
  property_count: 14
  slug: hacktron-cost-estimation-response-dto
- name: CreateCostEstimationDto
  property_count: 2
  slug: hacktron-create-cost-estimation-dto
- name: MergedReposResponseDto
  property_count: 2
  slug: hacktron-merged-repos-response-dto
- name: RestCreateScanDto
  property_count: 6
  slug: hacktron-rest-create-scan-dto
- name: RestFindingDetailResponseDto
  property_count: 21
  slug: hacktron-rest-finding-detail-response-dto
- name: RestHfwBatchRequestDto
  property_count: 1
  slug: hacktron-rest-hfw-batch-request-dto
- name: RestHfwBatchResponseDto
  property_count: 3
  slug: hacktron-rest-hfw-batch-response-dto
- name: RestHfwOsvFeedResponseDto
  property_count: 2
  slug: hacktron-rest-hfw-osv-feed-response-dto
- name: RestHfwVerdictResponseDto
  property_count: 10
  slug: hacktron-rest-hfw-verdict-response-dto
- name: RestScanResponseDto
  property_count: 12
  slug: hacktron-rest-scan-response-dto
- name: RestUpdateFindingDto
  property_count: 6
  slug: hacktron-rest-update-finding-dto
jsonld:
- class_count: 33
  name: Hacktron Context
  property_count: 112
  slug: hacktron-context
layout: provider
modified: '2026-10-29'
name: Hacktron
nav: Providers
network: true
overview: 'Hacktron publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including REST API - Cost Estimations API, REST API - Findings API, REST API - HFW API, and 2 more. Tagged areas include Artificial Intelligence, Automation, Integration, IoT, and Enterprise.


  The Hacktron catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Hacktron''s developer surface includes changelog, authentication, getting-started guide, API reference, documentation, engineering blog, and 35 more developer resources.'
random_paper: 18
rate_limits:
- limit_count: 1
  name: Hacktron Rate Limits
  slug: hacktron-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Hacktron API Rules
  rule_count: 50
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 2
  slug: hacktron-rules
score:
  band: developing
  composite: 52.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.5
  coverage:
    artifact_dirs: 36
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 35.6
    contract_quality: 63.1
    developer_ergonomics: 43.6
    discoverability: 87.5
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hacktron/hacktron-2026-11-03T133331.png
security:
- kind: authentication
  name: Hacktron Authentication
  slug: hacktron-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Hacktron Domain Security
  slug: hacktron-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Hacktron Vulnerability Disclosure
  slug: hacktron-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: hacktron-create-list-get-cost-estimation
  slug: hacktron-create-list-get-cost-estimation
  url: https://artifacts.apis.io/hacktron/skills/hacktron-create-list-get-cost-estimation.md
- name: hacktron-list-and-export-findings
  slug: hacktron-list-and-export-findings
  url: https://artifacts.apis.io/hacktron/skills/hacktron-list-and-export-findings.md
- name: hacktron-run-scan-and-fetch-findings
  slug: hacktron-run-scan-and-fetch-findings
  url: https://artifacts.apis.io/hacktron/skills/hacktron-run-scan-and-fetch-findings.md
slug: hacktron
tags:
- Artificial Intelligence
- Automation
- Integration
- IoT
- Enterprise
website: https://www.hacktron.ai/
---
