---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    pagination_ratio: false
    protected_resource_metadata: verified
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.4
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 25
  human_in_the_loop: 0
  name: Checkmarx Agentic Access
  operation_count: 61
  slug: checkmarx-agentic-access
  summary_line: 61 operations · 25 acting
api_count: 3
apis:
- baseURL: https://your-checkmarx-instance.com/cxrestapi
  baseurl_source: declared
  description: Manage applications that group related projects
  name: Checkmarx Applications API
  slug: checkmarx-applications-api
- baseURL: https://your-checkmarx-instance.com/cxrestapi
  baseurl_source: declared
  description: Obtain and manage authentication tokens via OAuth 2.0
  name: Checkmarx Authentication API
  slug: checkmarx-authentication-api
- baseURL: https://your-checkmarx-instance.com/cxrestapi
  baseurl_source: declared
  description: Manage project and tenant-level scan configuration
  name: Checkmarx Configuration API
  slug: checkmarx-configuration-api
- baseURL: https://your-checkmarx-instance.com/cxrestapi
  baseurl_source: declared
  description: Manage scan engines and engine servers
  name: Checkmarx Engines API
  slug: checkmarx-engines-api
- baseURL: https://your-checkmarx-instance.com/cxrestapi
  baseurl_source: declared
  description: Manage access control groups
  name: Checkmarx Groups API
  slug: checkmarx-groups-api
- baseURL: https://your-checkmarx-instance.com/cxrestapi
  baseurl_source: declared
  description: Query open source package information
  name: Checkmarx Packages API
  slug: checkmarx-packages-api
- baseURL: https://your-checkmarx-instance.com/cxrestapi
  baseurl_source: declared
  description: Manage scan configuration presets
  name: Checkmarx Presets API
  slug: checkmarx-presets-api
- baseURL: https://your-checkmarx-instance.com/cxrestapi
  baseurl_source: declared
  description: Manage scanning projects and their configuration
  name: Checkmarx Projects API
  slug: checkmarx-projects-api
- baseURL: https://your-checkmarx-instance.com/cxrestapi
  baseurl_source: declared
  description: Manage custom SAST queries and presets
  name: Checkmarx Queries API
  slug: checkmarx-queries-api
- baseURL: https://your-checkmarx-instance.com/cxrestapi
  baseurl_source: declared
  description: Generate and download scan reports
  name: Checkmarx Reports API
  slug: checkmarx-reports-api
- baseURL: https://your-checkmarx-instance.com/cxrestapi
  baseurl_source: declared
  description: Retrieve and manage scan results and findings
  name: Checkmarx Results API
  slug: checkmarx-results-api
- baseURL: https://your-checkmarx-instance.com/cxrestapi
  baseurl_source: declared
  description: Retrieve vulnerability and risk analysis results
  name: Checkmarx Risk Reports API
  slug: checkmarx-risk-reports-api
- baseURL: https://your-checkmarx-instance.com/cxrestapi
  baseurl_source: declared
  description: Trigger, monitor, and manage security scans
  name: Checkmarx Scans API
  slug: checkmarx-scans-api
- baseURL: https://your-checkmarx-instance.com/cxrestapi
  baseurl_source: declared
  description: Manage project and organization settings
  name: Checkmarx Settings API
  slug: checkmarx-settings-api
- baseURL: https://your-checkmarx-instance.com/cxrestapi
  baseurl_source: declared
  description: Manage teams and access control
  name: Checkmarx Teams API
  slug: checkmarx-teams-api
artifact_total: 103
collections:
- collection_type: postman
  name: Checkmarx One Applications API
  slug: postman-checkmarx-applications-api
- collection_type: postman
  name: Checkmarx One Applications Authentication API
  slug: postman-checkmarx-authentication-api
- collection_type: postman
  name: Checkmarx One Applications Configuration API
  slug: postman-checkmarx-configuration-api
- collection_type: postman
  name: Checkmarx One Applications Engines API
  slug: postman-checkmarx-engines-api
- collection_type: postman
  name: Checkmarx One Applications Groups API
  slug: postman-checkmarx-groups-api
- collection_type: postman
  name: Checkmarx One Applications Packages API
  slug: postman-checkmarx-packages-api
- collection_type: postman
  name: Checkmarx One Applications Presets API
  slug: postman-checkmarx-presets-api
- collection_type: postman
  name: Checkmarx One Applications Projects API
  slug: postman-checkmarx-projects-api
- collection_type: postman
  name: Checkmarx One Applications Queries API
  slug: postman-checkmarx-queries-api
- collection_type: postman
  name: Checkmarx One Applications Reports API
  slug: postman-checkmarx-reports-api
- collection_type: postman
  name: Checkmarx One Applications Results API
  slug: postman-checkmarx-results-api
- collection_type: postman
  name: Checkmarx One Applications Risk Reports API
  slug: postman-checkmarx-risk-reports-api
- collection_type: postman
  name: Checkmarx One Applications Scans API
  slug: postman-checkmarx-scans-api
- collection_type: postman
  name: Checkmarx One Applications Settings API
  slug: postman-checkmarx-settings-api
- collection_type: postman
  name: Checkmarx One Applications Teams API
  slug: postman-checkmarx-teams-api
- collection_type: open
  name: Checkmarx One Applications API
  slug: open-checkmarx-applications-api
- collection_type: open
  name: Checkmarx One Applications Authentication API
  slug: open-checkmarx-authentication-api
- collection_type: open
  name: Checkmarx One Applications Configuration API
  slug: open-checkmarx-configuration-api
- collection_type: open
  name: Checkmarx One Applications Engines API
  slug: open-checkmarx-engines-api
- collection_type: open
  name: Checkmarx One Applications Groups API
  slug: open-checkmarx-groups-api
- collection_type: open
  name: Checkmarx One API
  slug: open-checkmarx-one
- collection_type: open
  name: Checkmarx One Applications Packages API
  slug: open-checkmarx-packages-api
- collection_type: open
  name: Checkmarx One Applications Presets API
  slug: open-checkmarx-presets-api
- collection_type: open
  name: Checkmarx One Applications Projects API
  slug: open-checkmarx-projects-api
- collection_type: open
  name: Checkmarx One Applications Queries API
  slug: open-checkmarx-queries-api
- collection_type: open
  name: Checkmarx One Applications Reports API
  slug: open-checkmarx-reports-api
- collection_type: open
  name: Checkmarx One Applications Results API
  slug: open-checkmarx-results-api
- collection_type: open
  name: Checkmarx One Applications Risk Reports API
  slug: open-checkmarx-risk-reports-api
- collection_type: open
  name: Checkmarx SAST API
  slug: open-checkmarx-sast
- collection_type: open
  name: Checkmarx SCA API
  slug: open-checkmarx-sca
- collection_type: open
  name: Checkmarx One Applications Scans API
  slug: open-checkmarx-scans-api
- collection_type: open
  name: Checkmarx One Applications Settings API
  slug: open-checkmarx-settings-api
- collection_type: open
  name: Checkmarx One Applications Teams API
  slug: open-checkmarx-teams-api
common:
- group: commercial
  href: https://artifacts.apis.io/checkmarx/finops/checkmarx-finops.yml
  title: ''
  type: FinOps
  url: finops/checkmarx-finops.yml
- group: operate
  href: https://artifacts.apis.io/checkmarx/rate-limits/checkmarx-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/checkmarx-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/checkmarx/plans/checkmarx-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/checkmarx-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/checkmarx/rules/checkmarx-rules.yml
  title: ''
  type: Spectral
  url: rules/checkmarx-rules.yml
- group: design
  href: https://artifacts.apis.io/checkmarx/rules/checkmarx-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/checkmarx-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/checkmarx/vocabulary/checkmarx-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/checkmarx-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/checkmarx/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/checkmarx/data-model/checkmarx-data-model.yml
  title: ''
  type: DataModel
  url: data-model/checkmarx-data-model.yml
- group: operate
  href: https://artifacts.apis.io/checkmarx/changelog/checkmarx-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/checkmarx-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://checkmarx.com/trust/
- group: design
  href: https://artifacts.apis.io/checkmarx/errors/checkmarx-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/checkmarx-problem-types.yml
- group: design
  href: https://artifacts.apis.io/checkmarx/conformance/checkmarx-conformance.yml
  title: ''
  type: Conformance
  url: conformance/checkmarx-conformance.yml
- group: other
  href: https://artifacts.apis.io/checkmarx/overlays/checkmarx-checkmarx-applications-api-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/checkmarx-checkmarx-applications-api-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/checkmarx/llms/checkmarx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/checkmarx-llms.txt
- group: agent
  href: https://artifacts.apis.io/checkmarx/well-known/checkmarx-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/checkmarx-well-known.yml
- group: other
  href: https://artifacts.apis.io/checkmarx/hosts/checkmarx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/checkmarx-hosts.yml
- group: other
  href: https://artifacts.apis.io/checkmarx/vendors/checkmarx-vendors.yml
  title: ''
  type: Vendors
  url: vendors/checkmarx-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://checkmarx.com/pricing/
- group: other
  title: ''
  type: Leadership
  url: https://checkmarx.com/leadership/
- group: start
  title: ''
  type: GettingStarted
  url: https://checkmarx.com/learn/iac-security/quick-start-guide-to-iac-security
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/checkmarx/overview
- group: agent
  href: https://artifacts.apis.io/checkmarx/agentic-access/checkmarx-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/checkmarx-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/checkmarx/security/checkmarx-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/checkmarx-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/checkmarx/security/checkmarx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/checkmarx-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/checkmarx/authentication/checkmarx-authentication.yml
  title: ''
  type: Authentication
  url: authentication/checkmarx-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/checkmarx
- group: company
  title: ''
  type: Website
  url: https://www.checkmarx.com
- group: docs
  title: ''
  type: Documentation
  url: https://checkmarx.com/resource/documents/
- group: operate
  title: ''
  type: Support
  url: https://support.checkmarx.com/
- group: start
  title: ''
  type: Login
  url: https://checkmarx.com/login/
- group: company
  title: ''
  type: Blog
  url: https://checkmarx.com/blog/
- group: company
  title: ''
  type: News
  url: https://checkmarx.com/news/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/checkmarx
- group: operate
  title: ''
  type: StatusPage
  url: https://status.checkmarx.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://checkmarx.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://checkmarx.com/terms-of-use/
- group: design
  href: https://artifacts.apis.io/checkmarx/json-ld/checkmarx-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/checkmarx-context.jsonld
- group: docs
  href: https://artifacts.apis.io/checkmarx/json-schema/checkmarx-scan-result-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/checkmarx-scan-result-schema.json
- group: docs
  href: https://artifacts.apis.io/checkmarx/json-schema/checkmarx-vulnerability-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/checkmarx-vulnerability-schema.json
- group: design
  href: https://artifacts.apis.io/checkmarx/spectral/checkmarx-spectral.yml
  title: ''
  type: Spectral
  url: spectral/checkmarx-spectral.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://checkmarx.com/llms.txt
- group: other
  href: https://artifacts.apis.io/checkmarx/capabilities/checkmarx-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/checkmarx-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/checkmarx/terms/checkmarx-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/checkmarx-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/checkmarx/privacy/checkmarx-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/checkmarx-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/checkmarx/compliance/checkmarx-compliance.yml
  title: ''
  type: Attestations
  url: compliance/checkmarx-compliance.yml
- group: other
  href: https://artifacts.apis.io/checkmarx/eligibility/checkmarx-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/checkmarx-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/checkmarx/ai-preferences/checkmarx-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/checkmarx-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/checkmarx/data-license/checkmarx-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/checkmarx-data-license.yml
created: '2024'
description: Checkmarx is a leading application security testing solution provider, offering static application security testing (SAST), software composition analysis (SCA), and other security tools to help organizations identify and remediate vulnerabilities in their code.
finops:
- has_sources: true
  method: derived
  name: Checkmarx Finops
  primary_unit: ''
  service_category: ''
  slug: checkmarx-finops
  template: true
image: https://www.checkmarx.com/wp-content/uploads/2022/03/checkmarx-logo.svg
json_schemas:
- name: ApplicationListResponse
  property_count: 3
  slug: checkmarx-application-list-response
- name: Application
  property_count: 9
  slug: checkmarx-application
- name: CreateApplicationRequest
  property_count: 5
  slug: checkmarx-create-application-request
- name: CreateProjectRequest
  property_count: 7
  slug: checkmarx-create-project-request
- name: CreateReportRequest
  property_count: 2
  slug: checkmarx-create-report-request
- name: CreateScanRequest_2
  property_count: 5
  slug: checkmarx-create-scan-request-2
- name: CreateScanRequest
  property_count: 5
  slug: checkmarx-create-scan-request
- name: EngineServer
  property_count: 7
  slug: checkmarx-engine-server
- name: GitSettings
  property_count: 3
  slug: checkmarx-git-settings
- name: Group
  property_count: 4
  slug: checkmarx-group
- name: License
  property_count: 5
  slug: checkmarx-license
- name: PackageDetails
  property_count: 6
  slug: checkmarx-package-details
- name: Package
  property_count: 12
  slug: checkmarx-package
- name: Preset_2
  property_count: 4
  slug: checkmarx-preset-2
- name: Preset
  property_count: 5
  slug: checkmarx-preset
- name: Project_3
  property_count: 11
  slug: checkmarx-project-3
- name: ProjectConfiguration
  property_count: 7
  slug: checkmarx-project-configuration
- name: ProjectListResponse
  property_count: 3
  slug: checkmarx-project-list-response
- name: Project
  property_count: 10
  slug: checkmarx-project
- name: ProjectSettings
  property_count: 3
  slug: checkmarx-project-settings
- name: Query
  property_count: 7
  slug: checkmarx-query
- name: ReportStatus
  property_count: 2
  slug: checkmarx-report-status
- name: ResultListResponse
  property_count: 2
  slug: checkmarx-result-list-response
- name: Result
  property_count: 11
  slug: checkmarx-result
- name: ResultsSummary
  property_count: 5
  slug: checkmarx-results-summary
- name: RiskReport
  property_count: 6
  slug: checkmarx-risk-report
- name: Scan_2
  property_count: 7
  slug: checkmarx-scan-2
- name: Scan_3
  property_count: 7
  slug: checkmarx-scan-3
- name: ScanListResponse
  property_count: 3
  slug: checkmarx-scan-list-response
- name: Checkmarx Scan Result
  property_count: 19
  slug: checkmarx-scan-result
- name: ScanResultsStatistics
  property_count: 5
  slug: checkmarx-scan-results-statistics
- name: Scan
  property_count: 13
  slug: checkmarx-scan
- name: Team
  property_count: 4
  slug: checkmarx-team
- name: TokenResponse_2
  property_count: 4
  slug: checkmarx-token-response-2
- name: TokenResponse_3
  property_count: 3
  slug: checkmarx-token-response-3
- name: TokenResponse
  property_count: 4
  slug: checkmarx-token-response
- name: UpdateApplicationRequest
  property_count: 5
  slug: checkmarx-update-application-request
- name: UpdateProjectRequest
  property_count: 6
  slug: checkmarx-update-project-request
- name: UpdateResultRequest
  property_count: 2
  slug: checkmarx-update-result-request
- name: Checkmarx Vulnerability
  property_count: 18
  slug: checkmarx-vulnerability
jsonld:
- class_count: 0
  name: Checkmarx Context
  property_count: 10
  slug: checkmarx-context
layout: provider
modified: '2026-05-19'
name: Checkmarx
nav: Providers
network: true
overview: 'Checkmarx publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Applications API, Authentication API, Configuration API, and 12 more. Tagged areas include Application Security, Code Analysis, DevSecOps, SAST, and Security Testing.


  The Checkmarx catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Checkmarx''s developer surface includes changelog, pricing, getting-started guide, authentication, documentation, support, engineering blog, and 41 more developer resources.'
plans:
- name: Checkmarx Plans Pricing
  plan_count: 5
  slug: checkmarx-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 3
  name: Checkmarx Rate Limits
  slug: checkmarx-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Checkmarx — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: checkmarx-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Checkmarx API Rules
  rule_count: 17
  severity_counts:
    error: 14
    hint: 0
    info: 1
    warn: 2
  slug: checkmarx-rules
score:
  band: strong
  composite: 61.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.67
  coverage:
    artifact_dirs: 43
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 22.0
    contract_quality: 75.2
    developer_ergonomics: 50.6
    discoverability: 82.1
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 61.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/checkmarx/checkmarx-2026-06-20T174245.png
security:
- kind: authentication
  name: Checkmarx Authentication
  slug: checkmarx-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Checkmarx Domain Security
  slug: checkmarx-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Checkmarx Trust Center
  slug: checkmarx-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 5
skills:
- name: checkmarx-applications
  slug: checkmarx-applications-skill
- name: checkmarx-create-and-fetch-scan
  slug: checkmarx-create-and-fetch-scan
- name: checkmarx-manage-applications
  slug: checkmarx-manage-applications
- name: checkmarx-project-setup
  slug: checkmarx-project-setup
- name: checkmarx-reports-create-and-fetch
  slug: checkmarx-reports-create-and-fetch
slug: checkmarx
tags:
- Application Security
- Code Analysis
- DevSecOps
- SAST
- Security Testing
- Vulnerability Scanning
website: https://www.checkmarx.com
---
