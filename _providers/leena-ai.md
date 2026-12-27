---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    mcp_server: documented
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
  score: 30.9
  scored_at: '2026-12-26'
api_count: 5
apis:
- baseURL: https://us-east-1-aic.leena.ai
  baseurl_source: declared
  description: AI Colleague run metrics.
  name: Leena AI Analytics API
  slug: leena-ai-analytics-api
- baseURL: https://us-east-1-aic.leena.ai
  baseurl_source: declared
  description: Agent Operating Procedure execution and status.
  name: Leena AI AOP API
  slug: leena-ai-aop-api
- baseURL: https://auditlogs.leena.ai
  baseurl_source: contract
  description: Retrieve audit log records for the authenticated bot.
  name: Leena AI Audit Logs API
  slug: leena-ai-audit-logs-api
- baseURL: https://us-east-1-aic.leena.ai
  baseurl_source: declared
  description: Obtain a bearer token.
  name: Leena AI Authentication API
  slug: leena-ai-authentication-api
- baseURL: https://us-east-1-aic.leena.ai
  baseurl_source: declared
  description: Stage attachments and sync articles into the Leena Knowledge Base.
  name: Leena AI Knowledge Articles API
  slug: leena-ai-knowledge-articles-api
artifact_total: 21
collections:
- collection_type: open
  name: Leena AI External AOP Analytics API
  slug: open-leena-ai-analytics-api
- collection_type: open
  name: Leena AI External Analytics AOP API
  slug: open-leena-ai-aop-api
- collection_type: open
  name: Leena AI External AOP Analytics Audit Logs API
  slug: open-leena-ai-audit-logs-api
- collection_type: open
  name: Leena AI External AOP Analytics Authentication API
  slug: open-leena-ai-authentication-api
- collection_type: open
  name: Leena AI External AOP Analytics Knowledge Articles API
  slug: open-leena-ai-knowledge-articles-api
common:
- group: company
  title: ''
  type: Blog
  url: https://leena.ai/blog
- group: other
  href: https://artifacts.apis.io/leena-ai/overlays/leena-ai-aop-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/leena-ai-aop-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://leena.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.leena.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.leena.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.leena.ai/docs/external-aop-api-authentication-usage-guide
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.leena.ai/docs/getting-started
- group: start
  title: ''
  type: Quickstart
  url: https://docs.leena.ai/docs/quick-start-guide
- group: operate
  title: ''
  type: Support
  url: https://leena.ai/contact-us
- group: other
  title: ''
  type: Resources
  url: https://leena.ai/resources
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/leena-ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://leena.ai/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://leena.ai/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.leena.ai/changelog
- group: operate
  href: https://artifacts.apis.io/leena-ai/changelog/leena-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/leena-ai-changelog.yml
- group: agent
  href: https://artifacts.apis.io/leena-ai/mcp/leena-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/leena-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/leena-ai/authentication/leena-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/leena-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/leena-ai/scopes/leena-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/leena-ai-scopes.yml
- group: operate
  href: https://artifacts.apis.io/leena-ai/rate-limits/leena-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/leena-ai-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/leena-ai/errors/leena-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/leena-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/leena-ai/conventions/leena-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/leena-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/leena-ai/lifecycle/leena-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/leena-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/leena-ai/conformance/leena-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/leena-ai-conformance.yml
- group: auth
  href: https://artifacts.apis.io/leena-ai/security/leena-ai-trust-center.yml
  title: ''
  type: Compliance
  url: security/leena-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/leena-ai/security/leena-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/leena-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/leena-ai/security/leena-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/leena-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/leena-ai/security/leena-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/leena-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/leena-ai/security/leena-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leena-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/leena-ai/well-known/leena-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/leena-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/leena-ai/well-known/leena-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/leena-ai-well-known.yml
- group: build
  href: https://artifacts.apis.io/leena-ai/packages/leena-ai-packages.yml
  title: ''
  type: Packages
  url: packages/leena-ai-packages.yml
- group: agent
  href: https://artifacts.apis.io/leena-ai/llms/leena-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leena-ai-llms.txt
- group: design
  href: https://artifacts.apis.io/leena-ai/data-model/leena-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/leena-ai-data-model.yml
- group: agent
  href: https://artifacts.apis.io/leena-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/leena-ai/terms/leena-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/leena-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/leena-ai/privacy/leena-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/leena-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/leena-ai/eligibility/leena-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/leena-ai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/leena-ai/data-license/leena-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/leena-ai-data-license.yml
created: '2026-07-17'
description: 'Leena AI is an enterprise Agentic AI platform that deploys "AI Colleagues" — domain-specific, role-based autonomous agents — to automate back-office work across IT, HR, Finance, Procurement and Operations. Built on its proprietary WorkLM large language model, the platform pairs a no-code AI Colleagues Studio and Workflows Studio with Agent Operating Procedures (AOPs), guardrails, evals and approval paths. Its external developer surface is small but real: an OAuth 2.0 protected External AOP API for triggering and polling agent runs, an Audit Logs External API for compliance-grade activity export, a Knowledge Management REST connector for pushing knowledge base articles, and a first-party hosted MCP server plus an A2A endpoint that let third-party agents from Microsoft Copilot Studio, IBM watsonx Orchestrate, Salesforce Agentforce and ServiceNow call into Leena AI''s agents. The platform is region-partitioned across eight named regions and carries SOC 2 Type 2, ISO/IEC 27001/27017/27018/27701,
  HIPAA and CSA STAR certifications.'
image: https://assets.leena.ai/images/og/homepage_OG_image.webp
layout: provider
mcp_servers:
- description: Remote MCP server at leena.ai over HTTP; 3 tools listed.
  name: Leena AI MCP Server
  slug: leena-ai
modified: '2026-10-06'
name: Leena AI
nav: Providers
network: true
overview: 'Leena AI is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Analytics API, AOP API, Audit Logs API, and 2 more. Tagged areas include Company, Artificial Intelligence, AI Agents, Enterprise Software, and Human Resources.


  The Leena AI catalog on APIs.io includes 1 Spectral governance ruleset.


  Leena AI''s developer surface includes engineering blog, documentation, API reference, getting-started guide, quickstart, support, changelog, and 31 more developer resources.'
random_paper: 4
rate_limits:
- limit_count: 1
  name: Leena AI Rate Limits
  slug: leena-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Leena AI API Rules
  rule_count: 67
  severity_counts:
    error: 62
    hint: 0
    info: 3
    warn: 2
  slug: leena-ai-rules
scopes:
- name: Leena AI Scopes
  scope_count: 1
  slug: leena-ai-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 46.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.64
      facet: regulatory
      mean: 18.8
      score: 49.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.15
  coverage:
    artifact_dirs: 31
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 31.8
    contract_quality: 16.7
    developer_ergonomics: 57.6
    discoverability: 80.0
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.1
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 8
      marker_coverage: 100.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 49.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/leena-ai/leena-ai-2026-07-25T224821.png
security:
- kind: authentication
  name: Leena AI Authentication
  slug: leena-ai-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Leena AI Domain Security
  slug: leena-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Leena AI Vulnerability Disclosure
  slug: leena-ai-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Leena AI Trust Center
  slug: leena-ai-trust-center
  summary_line: SOC 2 Type 2, SOC 1, ISO/IEC 27001, ISO/IEC 27017:2015, ISO/IEC 27018:2019, ISO/IEC 27701, CSA STAR, HIPAA, FedRAMP Certified Class C
skill_count: 3
skills:
- name: leena-ai-export-audit-logs
  slug: leena-ai-export-audit-logs
  url: https://artifacts.apis.io/leena-ai/skills/leena-ai-export-audit-logs.md
- name: leena-ai-run-agent-procedure
  slug: leena-ai-run-agent-procedure
  url: https://artifacts.apis.io/leena-ai/skills/leena-ai-run-agent-procedure.md
- name: leena-ai-sync-knowledge-base
  slug: leena-ai-sync-knowledge-base
  url: https://artifacts.apis.io/leena-ai/skills/leena-ai-sync-knowledge-base.md
slug: leena-ai
tags:
- Company
- Artificial Intelligence
- AI Agents
- Enterprise Software
- Human Resources
- ITSM
- Employee Experience
- Workflow Automation
- Conversational AI
- MCP
- Knowledge Management
website: https://leena.ai
---
