---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Larridin Agentic Access
  operation_count: 41
  slug: larridin-agentic-access
  summary_line: 41 operations
api_count: 1
apis:
- baseURL: https://scout-api.larridin.com/api/v1
  baseurl_source: declared
  description: Organization- and department-level AI adoption metrics.
  name: Larridin Adoption API
  phrasing_intents:
  - id: getAdoptionOverview
    intent: Get an AI adoption overview
    question: How much AI adoption has my organization had this quarter?
  - id: getAdoptionTrends
    intent: Get AI adoption trends over time
    question: How has AI adoption trended week by week?
  - id: getAdoptionBreakdown
    intent: Break down AI adoption by tool or department
    question: Which tools have the highest adoption in a department?
  phrasing_ops: 3
  slug: larridin-adoption-api
- baseURL: https://scout-api.larridin.com/api/v1
  baseurl_source: declared
  description: AI proficiency scoring, prompt categories, and conversation metrics. Period-based selection.
  name: Larridin Proficiency API
  phrasing_intents:
  - id: getProficiencyScore
    intent: Compare AI proficiency scores over time
    question: How has our AI proficiency score changed from one period to the next?
  - id: getProficiencyTrends
    intent: Get time-series AI proficiency trends
    question: How has AI proficiency trended over time for a department?
  - id: getProficiencyPromptCategories
    intent: Break down AI proficiency by prompt topic
    question: Which prompt topics drive our AI proficiency score?
  - id: getProficiencyConversationMetrics
    intent: Get conversation-level AI interaction metrics
    question: How many AI interactions happened per conversation in a period?
  phrasing_ops: 4
  slug: larridin-proficiency-api
- baseURL: https://scout-api.larridin.com/api/v1
  baseurl_source: declared
  description: Survey campaigns, questions, options, and responses.
  name: Larridin Surveys API
  phrasing_intents:
  - id: getSurveys
    intent: List survey campaigns
    question: Which survey campaigns are running or completed?
  - id: getSurveysBySurveyId
    intent: Get a survey campaign
    question: What is the status and schedule of a survey campaign?
  - id: getSurveysBySurveyIdQuestions
    intent: List questions in a survey
    question: What questions are in a survey campaign?
  - id: getSurveysBySurveyIdQuestionsByQuestionIdOptions
    intent: Get answer options for a survey question
    question: What answer options does a survey question have?
  - id: getSurveysBySurveyIdQuestionsByQuestionIdResponses
    intent: List responses to a survey question
    question: Who answered a particular survey question and what did they say?
  phrasing_ops: 5
  slug: larridin-surveys-api
- baseURL: https://scout-api.larridin.com/api/v1
  baseurl_source: declared
  description: Browser and desktop AI tool adoption, policy enforcement, and unapproved tool discovery.
  name: Larridin Tools API
  phrasing_intents:
  - id: getToolsBrowserOverview
    intent: Get browser AI adoption overview
    question: What is the overall browser AI adoption rate for a period?
  - id: getToolsBrowserTrends
    intent: Get browser AI adoption over time
    question: How has browser AI adoption changed over time?
  - id: getToolsBrowserBreakdown
    intent: Break down browser AI usage
    question: Which tools are most used in the browser?
  - id: getToolsDesktopOverview
    intent: Get desktop AI adoption overview
    question: What is the overall desktop AI adoption rate?
  - id: getToolsDesktopTrends
    intent: Get desktop tool usage trends
    question: Which desktop tools are employees using most?
  - id: getToolsDesktopBreakdown
    intent: Break down desktop AI usage by tool
    question: Which tools are most used on the desktop?
  - id: getToolsByToolid
    intent: Get metrics for one tool over time
    question: How has a single tool been used over time?
  - id: getToolsUserToolUsage
    intent: Get user-level AI tool usage
    question: Which users are using which AI tools?
  phrasing_ops: 13
  slug: larridin-tools-api
- baseURL: https://scout-api.larridin.com/api/v1
  baseurl_source: declared
  description: Clustered workflow analysis, friction, recommendations, and tool verdicts.
  name: Larridin Workflow Intelligence API
  phrasing_intents:
  - id: getWorkflowOverview
    intent: Summarize workflow friction and AI clustering
    question: How much workflow friction is there across my organization?
  - id: getWorkflowCompletedPeriods
    intent: List completed workflow periods
    question: Which four-week periods have finished workflow data?
  - id: getWorkflowWorkflows
    intent: Break down clustered workflows for a period
    question: How are workflows clustered across the organization for a period?
  - id: getWorkflowWorkflowsByWorkflowid
    intent: Get one workflow's steps and recommendations
    question: What steps and recommendations does a specific workflow have?
  - id: getWorkflowRawWorkflows
    intent: Get per-user, per-day workflows
    question: Can I see the raw workflow data for specific users?
  - id: getWorkflowRecommendations
    intent: List workflow improvement recommendations
    question: What workflow improvements are recommended for a period?
  - id: getWorkflowReportingGroups
    intent: Break down workflow friction by reporting group
    question: How does workflow friction compare across reporting groups?
  - id: getWorkflowAiBreakdown
    intent: Compare AI vs. non-AI workflows
    question: How many workflows are AI-assisted versus not?
  phrasing_ops: 16
  slug: larridin-workflow-intelligence-api
artifact_total: 24
collections:
- collection_type: open
  name: Larridin Scout Adoption API
  slug: open-larridin-adoption-api
- collection_type: open
  name: Larridin Scout Adoption Proficiency API
  slug: open-larridin-proficiency-api
- collection_type: open
  name: Larridin Scout Adoption Surveys API
  slug: open-larridin-surveys-api
- collection_type: open
  name: Larridin Scout Adoption Tools API
  slug: open-larridin-tools-api
- collection_type: open
  name: Larridin Scout Adoption Workflow Intelligence API
  slug: open-larridin-workflow-intelligence-api
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://larridin.com/router/
- group: commercial
  href: https://artifacts.apis.io/larridin/plans/larridin-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/larridin-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/larridin/capabilities/larridin-capability-edges.yml
  title: Larridin Business Capability Map
  type: CapabilityMap
  url: capabilities/larridin-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/larridin/agentic-access/larridin-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/larridin-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/larridin/security/larridin-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/larridin-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://larridin.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.larridin.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.larridin.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.larridin.com/api/scout-api-v1-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.larridin.com/get-started
- group: start
  title: ''
  type: Quickstart
  url: https://docs.larridin.com/get-started/quickstart
- group: operate
  title: ''
  type: Support
  url: https://larridin.com/contact
- group: company
  title: ''
  type: Blog
  url: https://larridin.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://larridin.com/blog/rss.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/larridin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://larridin.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://larridin.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://app.larridin.com/
- group: build
  title: ''
  type: Integrations
  url: https://docs.larridin.com/integrations
- group: auth
  title: ''
  type: Compliance
  url: https://trust.larridin.com/
- group: auth
  title: ''
  type: Security
  url: https://trust.larridin.com/
- group: agent
  href: https://artifacts.apis.io/larridin/mcp/larridin-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/larridin-mcp.yml
- group: agent
  href: https://artifacts.apis.io/larridin/llms/larridin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/larridin-llms.txt
- group: agent
  href: https://artifacts.apis.io/larridin/well-known/larridin-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/larridin-well-known.yml
- group: auth
  href: https://artifacts.apis.io/larridin/authentication/larridin-authentication.yml
  title: ''
  type: Authentication
  url: authentication/larridin-authentication.yml
- group: auth
  href: https://artifacts.apis.io/larridin/scopes/larridin-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/larridin-scopes.yml
- group: design
  href: https://artifacts.apis.io/larridin/conventions/larridin-conventions.yml
  title: ''
  type: Conventions
  url: conventions/larridin-conventions.yml
- group: design
  href: https://artifacts.apis.io/larridin/conformance/larridin-conformance.yml
  title: ''
  type: Conformance
  url: conformance/larridin-conformance.yml
- group: design
  href: https://artifacts.apis.io/larridin/lifecycle/larridin-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/larridin-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/larridin/errors/larridin-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/larridin-problem-types.yml
- group: design
  href: https://artifacts.apis.io/larridin/data-model/larridin-data-model.yml
  title: ''
  type: DataModel
  url: data-model/larridin-data-model.yml
- group: auth
  href: https://artifacts.apis.io/larridin/security/larridin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/larridin-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/larridin/security/larridin-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/larridin-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/larridin/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/larridin/overlays/larridin-scout-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/larridin-scout-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/larridin/terms/larridin-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/larridin-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/larridin/privacy/larridin-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/larridin-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/larridin/eligibility/larridin-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/larridin-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/larridin/ai-preferences/larridin-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/larridin-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/larridin/data-license/larridin-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/larridin-data-license.yml
created: '2026-07-17'
description: Larridin is an enterprise AI intelligence platform that measures whether an organization's investment in AI is actually paying off across both its human and agent workforce. Its Scout product instruments AI usage through a managed browser extension and desktop agent, then joins that telemetry with source control, coding-assistant, incident, and work-tracking systems to report on AI adoption, AI fluency (proficiency), AI governance and shadow-tool risk, token spend, workflow intelligence, and Developer Intelligence — covering AI code share, velocity, quality, CI/CD delivery, reliability, agent effectiveness, agent readiness, and developer sentiment. Larridin exposes this data through the read-only Scout API v1 and a beta Model Context Protocol server for agents.
finops:
- has_sources: true
  method: derived
  name: Larridin Finops
  primary_unit: ''
  service_category: ''
  slug: larridin-finops
  template: true
image: https://larridin.com/assets/img/logo-header.webp
layout: provider
mcp_servers:
- description: 'Larridin publishes an official Model Context Protocol server that connects AI assistants and agents to Scout. It is enabled per organization: additional tools may be enabled for an organization and ac'
  name: Larridin MCP Server
  slug: larridin
modified: '2026-07-19'
name: Larridin
nav: Providers
network: true
overview: 'Larridin publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Adoption API, Proficiency API, Surveys API, and 2 more. Tagged areas include Company, Artificial Intelligence, AI Adoption, AI Governance, and Analytics.


  The Larridin catalog on APIs.io includes 1 Spectral governance ruleset.


  Larridin''s developer surface includes pricing, documentation, API reference, getting-started guide, quickstart, support, engineering blog, and 33 more developer resources.'
plans:
- name: Larridin Plans Pricing
  plan_count: 1
  slug: larridin-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Larridin API Rules
  rule_count: 65
  severity_counts:
    error: 61
    hint: 0
    info: 2
    warn: 2
  slug: larridin-rules
scopes:
- name: Larridin Scopes
  scope_count: 4
  slug: larridin-scopes
  summary_line: 4 scopes · authorizationCode/deviceCode
score:
  band: strong
  composite: 58.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.84
      facet: regulatory
      mean: 15.1
      score: 40.7
      weight: 0.15
    base: 54.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.82
  coverage:
    artifact_dirs: 36
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 31.8
    contract_quality: 56.4
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 14.3
  previous_composite: 58.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/larridin/larridin-2026-07-25T224539.png
security:
- kind: authentication
  name: Larridin Authentication
  slug: larridin-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Larridin Domain Security
  slug: larridin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Larridin Vulnerability Disclosure
  slug: larridin-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Larridin Trust Center
  slug: larridin-trust-center
  summary_line: SOC 2, HIPAA, GDPR
skill_count: 4
skills:
- name: Report AI adoption across the organization
  slug: larridin-ai-adoption-report
  url: https://artifacts.apis.io/larridin/skills/larridin-ai-adoption-report.md
- name: Measure AI fluency and pair it with survey sentiment
  slug: larridin-ai-fluency-and-sentiment
  url: https://artifacts.apis.io/larridin/skills/larridin-ai-fluency-and-sentiment.md
- name: Audit shadow AI and policy enforcement
  slug: larridin-shadow-ai-governance-audit
  url: https://artifacts.apis.io/larridin/skills/larridin-shadow-ai-governance-audit.md
- name: Review workflow friction and tool impact
  slug: larridin-workflow-friction-review
  url: https://artifacts.apis.io/larridin/skills/larridin-workflow-friction-review.md
slug: larridin
tags:
- Company
- Artificial Intelligence
- AI Adoption
- AI Governance
- Analytics
- Developer Productivity
- Developer Intelligence
- Workflow Intelligence
- Enterprise Software
- Observability
website: https://larridin.com/
---
