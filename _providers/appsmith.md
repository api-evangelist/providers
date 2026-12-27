---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: templated
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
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
  score: 33.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Appsmith Agentic Access
  operation_count: 5
  slug: appsmith-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 1
apis:
- baseURL: https://app.appsmith.com/api/v1
  baseurl_source: declared
  description: Low-code application management
  name: Appsmith Applications API
  phrasing_intents:
  - id: listApplications
    intent: List low-code applications
    question: Which apps have we built in Appsmith so far?
  - id: createApplication
    intent: Create a new low-code application
    question: How do I start a brand-new internal tool app programmatically?
  - id: getApplication
    intent: Get details of one application
    question: How can I look up the details of a single app when I know its ID?
  phrasing_ops: 3
  slug: appsmith-applications-api
- baseURL: https://app.appsmith.com/api/v1
  baseurl_source: declared
  description: Workspace organization and management
  name: Appsmith Workspaces API
  phrasing_intents:
  - id: listWorkspaces
    intent: List workspaces I can access
    question: Which Appsmith workspaces do I have access to?
  phrasing_ops: 1
  slug: appsmith-workspaces-api
- baseURL: https://app.appsmith.com/api/v1
  baseurl_source: declared
  description: Connected datasource management
  name: Appsmith Data Sources API
  phrasing_intents:
  - id: listDatasources
    intent: List connected datasources
    question: Which databases and APIs are connected to our Appsmith apps?
  phrasing_ops: 1
  slug: appsmith-data-sources-api
artifact_total: 26
collections:
- collection_type: open
  name: Appsmith Applications API
  slug: open-appsmith-applications-api
- collection_type: open
  name: Appsmith Applications Datasources API
  slug: open-appsmith-datasources-api
- collection_type: open
  name: Appsmith Applications Workspaces API
  slug: open-appsmith-workspaces-api
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/appsmithorg/appsmith/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/appsmithorg/appsmith/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/appsmithorg/appsmith/blob/release/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/appsmithorg/appsmith/blob/release/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/appsmithorg/appsmith/blob/release/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/appsmithorg/appsmith/blob/release/LICENSE
- group: agent
  href: https://artifacts.apis.io/appsmith/agentic-access/appsmith-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/appsmith-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/appsmith/security/appsmith-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/appsmith-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/appsmith/security/appsmith-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/appsmith-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/appsmith/authentication/appsmith-authentication.yml
  title: ''
  type: Authentication
  url: authentication/appsmith-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/appsmith
- group: company
  title: ''
  type: Website
  url: https://www.appsmith.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.appsmith.com
- group: agent
  href: https://artifacts.apis.io/appsmith/mcp/appsmith-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/appsmith-mcp.yml
- group: build
  href: https://artifacts.apis.io/appsmith/mcp/appsmith-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/appsmith-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/appsmith/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/appsmith/errors/appsmith-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/appsmith-error-codes.yml
- group: design
  href: https://artifacts.apis.io/appsmith/conventions/appsmith-conventions.yml
  title: ''
  type: Conventions
  url: conventions/appsmith-conventions.yml
- group: design
  href: https://artifacts.apis.io/appsmith/data-model/appsmith-data-model.yml
  title: ''
  type: DataModel
  url: data-model/appsmith-data-model.yml
- group: design
  href: https://artifacts.apis.io/appsmith/conformance/appsmith-conformance.yml
  title: ''
  type: Conformance
  url: conformance/appsmith-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.appsmith.com/
- group: auth
  href: https://artifacts.apis.io/appsmith/security/appsmith-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/appsmith-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/appsmith/lifecycle/appsmith-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/appsmith-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.appsmith.com
- group: operate
  href: https://artifacts.apis.io/appsmith/changelog/appsmith-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/appsmith-changelog.yml
- group: build
  href: https://artifacts.apis.io/appsmith/cli/appsmith-cli.yml
  title: ''
  type: CLI
  url: cli/appsmith-cli.yml
- group: design
  href: https://artifacts.apis.io/appsmith/components/appsmith-components.yml
  title: ''
  type: Components
  url: components/appsmith-components.yml
- group: build
  href: https://artifacts.apis.io/appsmith/packages/appsmith-packages.yml
  title: ''
  type: Packages
  url: packages/appsmith-packages.yml
- group: operate
  href: https://artifacts.apis.io/appsmith/rate-limits/appsmith-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/appsmith-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/appsmith/plans/appsmith-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/appsmith-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/appsmith/finops/appsmith-finops.yml
  title: ''
  type: FinOps
  url: finops/appsmith-finops.yml
- group: build
  href: https://artifacts.apis.io/appsmith/integrations/_index.yml
  title: ''
  type: Integrations
  url: integrations/_index.yml
- group: agent
  href: https://artifacts.apis.io/appsmith/llms/appsmith-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/appsmith-llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/appsmithorg
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.appsmith.com/getting-started
- group: operate
  title: ''
  type: Support
  url: https://community.appsmith.com
- group: company
  title: ''
  type: Blog
  url: https://www.appsmith.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.appsmith.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.appsmith.com/user/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.appsmith.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.appsmith.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/appsmith/terms/appsmith-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/appsmith-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/appsmith/privacy/appsmith-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/appsmith-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/appsmith/eligibility/appsmith-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/appsmith-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/appsmith/data-license/appsmith-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/appsmith-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/appsmithorg/kite-claude-plugin
created: 2026-03-27
description: 'Appsmith is an open source (Apache-2.0) low-code platform for building internal tools, admin panels and workflow applications on top of 25+ databases and any REST or GraphQL API. It runs self-hosted via Docker, Kubernetes or Helm, or as Appsmith Cloud. Its agent surface is a first-party Model Context Protocol server bundled into the Appsmith image and fronted at /mcp, exposing 61 tools that build and edit applications under the calling user''s own permissions; it ships disabled by default and requires a per-user mcp_ token. Appsmith publishes no public REST API reference: the platform API at /api/v1 is undocumented editor traffic and its springdoc OpenAPI surface is disabled by default and authenticated when enabled.'
examples:
- key_count: 8
  name: Application Example
  slug: application-example
finops:
- has_sources: true
  method: derived
  name: Appsmith Finops
  primary_unit: user
  service_category: ''
  slug: appsmith-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/appsmith.png
json_schemas:
- name: Application
  property_count: 8
  slug: application
- name: Datasource
  property_count: 4
  slug: appsmith-datasource
- name: Workspace
  property_count: 3
  slug: appsmith-workspace
json_structures:
- name: Application Structure
  property_count: 0
  slug: application-structure
jsonld:
- class_count: 10
  name: Appsmith Context
  property_count: 0
  slug: appsmith-context
layout: provider
mcp_servers:
- description: Remote MCP server at {your-appsmith-instance} requiring an API key; 61 tools listed.
  name: Appsmith MCP server
  slug: appsmith-mcp-server
modified: '2026-09-04'
name: Appsmith
nav: Providers
network: true
overview: 'Appsmith publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Applications API, Workspaces API, and Data Sources API. Tagged areas include Low-Code, Open Source, Internal Tools, Workflow Automation, and Developer Tools.


  The Appsmith catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Appsmith''s developer surface includes authentication, documentation, changelog, CLI, getting-started guide, support, engineering blog, and 39 more developer resources.'
plans:
- name: Appsmith Plans Pricing
  plan_count: 4
  slug: appsmith-plans-pricing
- name: Appsmith Price Estimates
  plan_count: 0
  slug: appsmith-price-estimates
random_paper: 30
rate_limits:
- limit_count: 6
  name: Appsmith Rate Limits
  slug: appsmith-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Appsmith — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: appsmith-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: Appsmith API Rules
  rule_count: 23
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 14
  slug: appsmith-spectral-rules
score:
  band: exemplar
  composite: 67.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: base
      contribution: 3.31
      facet: open_source
      score: 94.8
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.59
  coverage:
    artifact_dirs: 44
    catalog_earned: 86.4
    catalog_earned_first_party: 24.0
    catalog_gap: 28.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 27.3
    contract_quality: 70.2
    developer_ergonomics: 45.9
    discoverability: 61.7
    operational_transparency: 69.0
  open_source:
    applies: true
    score: 94.8
  previous_composite: 67.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/appsmith/appsmith-2026-06-20T172348.png
security:
- kind: authentication
  name: Appsmith Authentication
  slug: appsmith-authentication
  summary_line: cookie/http-bearer/apiKey · 3 schemes
- kind: domain-security
  name: Appsmith Domain Security
  slug: appsmith-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Appsmith Vulnerability Disclosure
  slug: appsmith-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Appsmith Trust Center
  slug: appsmith-trust-center
  summary_line: SOC 2
skill_count: 2
skills:
- name: appsmith-build-internal-tool
  slug: appsmith-build-internal-tool
  url: https://artifacts.apis.io/appsmith/skills/appsmith-build-internal-tool.md
- name: appsmith-governed-change
  slug: appsmith-governed-change
  url: https://artifacts.apis.io/appsmith/skills/appsmith-governed-change.md
slug: appsmith
tags:
- Low-Code
- Open Source
- Internal Tools
- Workflow Automation
- Developer Tools
website: https://www.appsmith.com
---
