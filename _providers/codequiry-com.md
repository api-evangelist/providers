---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 60.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Codequiry Agentic Access
  operation_count: 38
  slug: codequiry-com-agentic-access
  summary_line: 38 operations · 11 acting
api_count: 1
apis:
- baseURL: https://codequiry.com/api/v1
  baseurl_source: declared
  description: Validate credentials and read account/quota.
  name: Codequiry Auth API
  slug: codequiry-com-auth-api
- baseURL: https://codequiry.com/api/v1
  baseurl_source: declared
  description: Create, list, update, and delete checks.
  name: Codequiry Checks API
  slug: codequiry-com-checks-api
- baseURL: https://codequiry.com/api/v1
  baseurl_source: declared
  description: Languages and engine (test type) catalogs.
  name: Codequiry Reference API
  slug: codequiry-com-reference-api
- baseURL: https://codequiry.com/api/v1
  baseurl_source: declared
  description: Overview, detailed matches, AI detection, summaries, and exports.
  name: Codequiry Results API
  slug: codequiry-com-results-api
- baseURL: https://codequiry.com/api/v1
  baseurl_source: declared
  description: Start analysis and track progress.
  name: Codequiry Run API
  slug: codequiry-com-run-api
- baseURL: https://codequiry.com/api/v1
  baseurl_source: declared
  description: Upload code and manage submissions within a check.
  name: Codequiry Submissions API
  slug: codequiry-com-submissions-api
artifact_total: 26
common:
- group: agent
  href: https://artifacts.apis.io/codequiry-com/agentic-access/codequiry-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/codequiry-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/codequiry-com/rate-limits/codequiry-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/codequiry-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/codequiry-com/plans/codequiry-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/codequiry-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/codequiry-com/rules/codequiry-com-rules.yml
  title: ''
  type: Spectral
  url: rules/codequiry-com-rules.yml
- group: design
  href: https://artifacts.apis.io/codequiry-com/json-ld/codequiry-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/codequiry-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/codequiry-com/vocabulary/codequiry-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/codequiry-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/codequiry-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/codequiry-com/data-model/codequiry-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/codequiry-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/codequiry-com/cli/codequiry-com-cli.yml
  title: ''
  type: CLI
  url: cli/codequiry-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/codequiry-com/changelog/codequiry-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/codequiry-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/codequiry-com/conventions/codequiry-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/codequiry-com-conventions.yml
- group: operate
  href: https://artifacts.apis.io/codequiry-com/lifecycle/codequiry-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/codequiry-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/codequiry-com/lifecycle/codequiry-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/codequiry-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/codequiry-com/errors/codequiry-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/codequiry-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/codequiry-com/errors/codequiry-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/codequiry-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/codequiry-com/conformance/codequiry-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/codequiry-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/codequiry-com/overlays/codequiry-com-mcp-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/codequiry-com-mcp-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/codequiry-com/llms/codequiry-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/codequiry-com-llms.txt
- group: build
  href: https://artifacts.apis.io/codequiry-com/mcp/codequiry-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/codequiry-com-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/codequiry-com/well-known/codequiry-com-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/codequiry-com-support-security.txt
- group: agent
  href: https://artifacts.apis.io/codequiry-com/well-known/codequiry-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/codequiry-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/codequiry-com/hosts/codequiry-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/codequiry-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/codequiry-com/integrations/codequiry-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/codequiry-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/codequiry-com/vendors/codequiry-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/codequiry-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/codequiry-com/packages/codequiry-com-packages.yml
  title: ''
  type: Packages
  url: packages/codequiry-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/codequiry-com/authentication/codequiry-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/codequiry-com-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://codequiry.com/
- group: docs
  title: ''
  type: Documentation
  url: https://codequiry.com/usage/api
- group: docs
  title: ''
  type: APIReference
  url: https://codequiry.com/usage/api/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://codequiry.com/usage/api/getting-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://codequiry.com/usage/api/changelog
- group: build
  title: ''
  type: SDKs
  url: https://codequiry.com/sdks
- group: agent
  title: ''
  type: MCPServer
  url: https://codequiry.com/mcp
- group: company
  title: ''
  type: Blog
  url: https://codequiry.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://codequiry.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.codequiry.com/signup
- group: start
  title: ''
  type: Login
  url: https://dashboard.codequiry.com/signin
- group: operate
  title: ''
  type: Support
  url: https://support.codequiry.com/
- group: operate
  title: ''
  type: Contact
  url: https://codequiry.com/contact
- group: company
  title: ''
  type: About
  url: https://codequiry.com/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://codequiry.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://codequiry.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/codequiry-com/security/codequiry-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/codequiry-com-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/codequiry-com/terms/codequiry-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/codequiry-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/codequiry-com/privacy/codequiry-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/codequiry-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/codequiry-com/eligibility/codequiry-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/codequiry-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/codequiry-com/ai-preferences/codequiry-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/codequiry-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/codequiry-com/data-license/codequiry-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/codequiry-com-data-license.yml
created: '2026-11-04'
description: Codequiry is a code plagiarism checker and AI-written code detector for programming assignments. It scans source code submissions against peer submissions, GitHub, Stack Overflow and the wider web, and offers a developer API (with getting-started guide, interactive reference, changelog and SDKs), LMS integrations and an MCP server so similarity checks can be automated from other tools.
image: https://codequiry.com/assets/img/logo/Image%20(2).png
json_schemas:
- name: Account
  property_count: 8
  slug: codequiry-com-account
- name: AIResults
  property_count: 7
  slug: codequiry-com-airesults
- name: Check
  property_count: 11
  slug: codequiry-com-check
- name: EngineStatus
  property_count: 6
  slug: codequiry-com-engine-status
- name: KeyValidation
  property_count: 4
  slug: codequiry-com-key-validation
- name: QuickCheckResult
  property_count: 4
  slug: codequiry-com-quick-check-result
- name: RemoteFile
  property_count: 7
  slug: codequiry-com-remote-file
- name: TestTypeList
  property_count: 6
  slug: codequiry-com-test-type-list
- name: ViewerResults
  property_count: 15
  slug: codequiry-com-viewer-results
jsonld:
- class_count: 25
  name: Codequiry Com Context
  property_count: 112
  slug: codequiry-com-context
layout: provider
mcp_servers:
- description: ''
  name: Codequiry MCP Server
  slug: mcp
modified: '2026-11-04'
name: Codequiry
nav: Providers
network: true
overview: 'Codequiry publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Auth API, Checks API, Reference API, and 3 more. Tagged areas include Company, Code Plagiarism, AI Code Detection, Education, and Source Code Analysis.


  The Codequiry catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Codequiry''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 41 more developer resources.'
plans:
- name: Codequiry Plans Pricing
  plan_count: 4
  slug: codequiry-com-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 1
  name: Codequiry Rate Limits
  slug: codequiry-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Codequiry API Rules
  rule_count: 65
  severity_counts:
    error: 58
    hint: 0
    info: 2
    warn: 5
  slug: codequiry-com-rules
score:
  band: strong
  composite: 62.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.89
      facet: regulatory
      mean: 18.4
      score: 24.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.11
  coverage:
    artifact_dirs: 36
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 35.6
    contract_quality: 73.9
    developer_ergonomics: 59.9
    discoverability: 75.0
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 62.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Codequiry Authentication
  slug: codequiry-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Codequiry Domain Security
  slug: codequiry-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: quick-check
  slug: codequiry-com-quick-check
  url: https://artifacts.apis.io/codequiry-com/skills/codequiry-com-quick-check.md
- name: read-check-results
  slug: codequiry-com-read-check-results
  url: https://artifacts.apis.io/codequiry-com/skills/codequiry-com-read-check-results.md
- name: run-a-plagiarism-check
  slug: codequiry-com-run-a-plagiarism-check
  url: https://artifacts.apis.io/codequiry-com/skills/codequiry-com-run-a-plagiarism-check.md
slug: codequiry-com
tags:
- Company
- Code Plagiarism
- AI Code Detection
- Education
- Source Code Analysis
- Academic Integrity
- MCP
website: https://codequiry.com/
---
