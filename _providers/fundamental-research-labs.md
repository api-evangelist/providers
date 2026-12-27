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
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Fundamental Research Labs Agentic Access
  operation_count: 13
  slug: fundamental-research-labs-agentic-access
  summary_line: 13 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.shortcut.ai
  baseurl_source: declared
  description: API key authentication and verification
  name: Fundamental Research Labs Authentication API
  phrasing_intents:
  - id: getApiSpreadsheetsVerify
    intent: Verify an API key or access token
    question: How do I check that my API key is valid?
  phrasing_ops: 1
  slug: fundamental-research-labs-authentication-api
- baseURL: https://api.shortcut.ai
  baseurl_source: declared
  description: Spreadsheet processing and automation endpoints
  name: Fundamental Research Labs Spreadsheets API
  phrasing_intents:
  - id: postApiSpreadsheets
    intent: Process a spreadsheet with a prompt
    question: How do I get a spreadsheet processed from a plain-language prompt?
  - id: getApiSpreadsheets
    intent: List my spreadsheet processing runs
    question: What spreadsheet processing jobs have I run recently?
  - id: getApiSpreadsheetsModels
    intent: List available spreadsheet processing models
    question: Which models can I use to process spreadsheets?
  - id: getApiSpreadsheetsSkills
    intent: List available spreadsheet skills
    question: What skills can I apply to spreadsheet jobs?
  - id: postApiSpreadsheetsSkillsImport
    intent: Import a portable spreadsheet skill
    question: How do I import a portable skill bundle into my spreadsheet skills?
  - id: getApiSpreadsheetsSkillsBySkillIdExport
    intent: Export a spreadsheet skill
    question: How do I export a personal spreadsheet skill as a portable bundle?
  - id: postApiSpreadsheetsUpload
    intent: Upload a file for spreadsheet jobs
    question: How do I upload an Excel file so I can process it with a prompt?
  - id: postApiSpreadsheetsByRunIdCancel
    intent: Cancel a spreadsheet processing job
    question: How do I stop a spreadsheet job that's still running?
  phrasing_ops: 11
  slug: fundamental-research-labs-spreadsheets-api
- baseURL: https://api.shortcut.ai
  baseurl_source: declared
  description: 'Export team usage metrics for reporting, finance, and internal analytics. Usage Metrics in Shortcut provides a prefilled request with your team_id; use this reference to customize date range, format, '
  name: Fundamental Research Labs Usage API
  phrasing_intents:
  - id: getApiV1TeamUsageExport
    intent: Export team usage metrics
    question: How much has my team used Shortcut over the last month?
  phrasing_ops: 1
  slug: fundamental-research-labs-usage-api
artifact_total: 21
asyncapis:
- description: ''
  name: Fundamental Research Labs Webhooks
  slug: fundamental-research-labs-webhooks
collections:
- collection_type: postman
  name: Shortcut Authentication API
  slug: postman-fundamental-research-labs-authentication-api
- collection_type: postman
  name: Shortcut Authentication Spreadsheets API
  slug: postman-fundamental-research-labs-spreadsheets-api
- collection_type: postman
  name: Shortcut Authentication Usage API
  slug: postman-fundamental-research-labs-usage-api
- collection_type: open
  name: Shortcut Authentication API
  slug: open-fundamental-research-labs-authentication-api
- collection_type: open
  name: Shortcut Authentication Spreadsheets API
  slug: open-fundamental-research-labs-spreadsheets-api
- collection_type: open
  name: Shortcut Authentication Usage API
  slug: open-fundamental-research-labs-usage-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/fundamental-research-labs/overview
- group: company
  title: ''
  type: Website
  url: https://fundamentalresearchlabs.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://shortcut.ai/docs
- group: docs
  title: ''
  type: Documentation
  url: https://shortcut.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://shortcut.ai/docs/platform-api
- group: start
  title: ''
  type: GettingStarted
  url: https://shortcut.ai/docs/platform-api
- group: commercial
  title: ''
  type: Pricing
  url: https://shortcut.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://shortcut.ai/shortcut
- group: company
  title: ''
  type: Blog
  url: https://shortcut.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://shortcut.ai/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shortcut.ai/privacy/policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shortcut.ai/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fundamental-research-labs
- group: auth
  title: ''
  type: Compliance
  url: https://shortcut.ai/pricing
- group: auth
  href: https://artifacts.apis.io/fundamental-research-labs/authentication/fundamental-research-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fundamental-research-labs-authentication.yml
- group: build
  href: https://artifacts.apis.io/fundamental-research-labs/packages/fundamental-research-labs-packages.yml
  title: ''
  type: Packages
  url: packages/fundamental-research-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/fundamental-research-labs/cli/fundamental-research-labs-cli.yml
  title: ''
  type: CLI
  url: cli/fundamental-research-labs-cli.yml
- group: agent
  href: https://artifacts.apis.io/fundamental-research-labs/mcp/fundamental-research-labs-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/fundamental-research-labs-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fundamental-research-labs/llms/fundamental-research-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fundamental-research-labs-llms.txt
- group: other
  href: https://artifacts.apis.io/fundamental-research-labs/overlays/fundamental-research-labs-shortcut-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fundamental-research-labs-shortcut-overlay.yaml
- group: design
  href: https://artifacts.apis.io/fundamental-research-labs/conformance/fundamental-research-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fundamental-research-labs-conformance.yml
- group: design
  href: https://artifacts.apis.io/fundamental-research-labs/errors/fundamental-research-labs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fundamental-research-labs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fundamental-research-labs/lifecycle/fundamental-research-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fundamental-research-labs-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fundamental-research-labs/conventions/fundamental-research-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fundamental-research-labs-conventions.yml
- group: design
  href: https://artifacts.apis.io/fundamental-research-labs/data-model/fundamental-research-labs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fundamental-research-labs-data-model.yml
- group: design
  href: https://artifacts.apis.io/fundamental-research-labs/asyncapi/fundamental-research-labs-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fundamental-research-labs-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/fundamental-research-labs/changelog/fundamental-research-labs-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fundamental-research-labs-changelog.yml
- group: operate
  href: https://artifacts.apis.io/fundamental-research-labs/rate-limits/fundamental-research-labs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fundamental-research-labs-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fundamental-research-labs/plans/fundamental-research-labs-plans.yml
  title: ''
  type: Plans
  url: plans/fundamental-research-labs-plans.yml
- group: agent
  href: https://artifacts.apis.io/fundamental-research-labs/agentic-access/fundamental-research-labs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fundamental-research-labs-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/fundamental-research-labs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/fundamental-research-labs/security/fundamental-research-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fundamental-research-labs-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/fundamental-research-labs/terms/fundamental-research-labs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fundamental-research-labs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fundamental-research-labs/privacy/fundamental-research-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fundamental-research-labs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fundamental-research-labs/compliance/fundamental-research-labs-compliance.yml
  title: ''
  type: Attestations
  url: compliance/fundamental-research-labs-compliance.yml
- group: other
  href: https://artifacts.apis.io/fundamental-research-labs/eligibility/fundamental-research-labs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fundamental-research-labs-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fundamental-research-labs/ai-preferences/fundamental-research-labs-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fundamental-research-labs-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fundamental-research-labs/data-license/fundamental-research-labs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fundamental-research-labs-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/fundamental-research-labs/shortcutxl-plugins
created: '2026-07-17'
description: Fundamental Research Labs (formerly Altera) is an applied AI research company building autonomous, collaborative AI agents, founded by researchers from MIT EECS, the Stanford NLP Group, Google X, and Citadel and backed by Andreessen Horowitz and Prosus. Its flagship product, Shortcut, is an AI analyst for Excel that turns natural-language prompts into full spreadsheet models — LBOs, DCFs, three-statement models, waterfalls — and ships a web app, desktop app, Excel and Google Sheets plugins, a ShortcutXL terminal agent (CLI), and a Platform API. The Shortcut Platform API lets teams submit spreadsheet-automation jobs, poll status, download generated workbooks, upload context files, list agent skills, and export organization usage data programmatically using API-key bearer authentication.
finops:
- has_sources: true
  method: derived
  name: Fundamental Research Labs Finops
  primary_unit: seat
  service_category: ''
  slug: fundamental-research-labs-finops
  template: false
image: https://shortcut.ai/og-image.png
layout: provider
modified: '2026-07-19'
name: Fundamental Research Labs
nav: Providers
network: true
overview: 'Fundamental Research Labs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Authentication API, Spreadsheets API, and Usage API. Tagged areas include Company, Artificial Intelligence, Spreadsheets, Excel, and Financial Modeling.


  The Fundamental Research Labs catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Fundamental Research Labs'' developer surface includes documentation, API reference, getting-started guide, pricing, signup flow, engineering blog, support, and 32 more developer resources.'
plans:
- name: Fundamental Research Labs Plans
  plan_count: 4
  slug: fundamental-research-labs-plans
- name: Fundamental Research Labs Price Estimates
  plan_count: 0
  slug: fundamental-research-labs-price-estimates
random_paper: 0
rate_limits:
- limit_count: 5
  name: Fundamental Research Labs Rate Limits
  slug: fundamental-research-labs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Fundamental Research Labs API Rules
  rule_count: 50
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 4
  slug: fundamental-research-labs-rules
score:
  band: developing
  composite: 44.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 15.1
      score: 9.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.94
  coverage:
    artifact_dirs: 39
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 31.8
    contract_quality: 53.0
    developer_ergonomics: 23.8
    discoverability: 73.2
    operational_transparency: 54.8
  previous_composite: 44.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fundamental-research-labs/fundamental-research-labs-2026-07-25T215308.png
security:
- kind: authentication
  name: Fundamental Research Labs Authentication
  slug: fundamental-research-labs-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Fundamental Research Labs Domain Security
  slug: fundamental-research-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: Export team usage metrics
  slug: fundamental-research-labs-export-team-usage
  url: https://artifacts.apis.io/fundamental-research-labs/skills/fundamental-research-labs-export-team-usage.md
- name: Generate a spreadsheet from a prompt
  slug: fundamental-research-labs-generate-spreadsheet
  url: https://artifacts.apis.io/fundamental-research-labs/skills/fundamental-research-labs-generate-spreadsheet.md
- name: Upload files and run an analysis with skills
  slug: fundamental-research-labs-upload-and-analyze
  url: https://artifacts.apis.io/fundamental-research-labs/skills/fundamental-research-labs-upload-and-analyze.md
slug: fundamental-research-labs
tags:
- Company
- Artificial Intelligence
- Spreadsheets
- Excel
- Financial Modeling
- Agents
- Automation
- Productivity
- Data Analysis
website: https://fundamentalresearchlabs.ai
---
