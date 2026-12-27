---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Mintlify Agentic Access
  operation_count: 8
  slug: mintlify-agentic-access
  summary_line: 8 operations · 3 acting
api_count: 1
apis:
- description: Mintlify is a developer documentation platform that helps product and engineering teams create, maintain, and host modern docs. It uses a docs‑as‑code workflow (Markdown in your repo) with a rich comp
  name: Mintlify
  slug: mintlify
- baseURL: https://api.mintlify.com
  baseurl_source: spec
  description: Programmatic documentation editing via AI agent jobs.
  name: Mintlify Agent API
  phrasing_intents:
  - id: createAgentJob
    intent: Run an agent job on a project
    question: How do I send a list of messages to an agent for a project?
  - id: getAgentJob
    intent: Get an agent job
    question: What is the status of an agent job I started?
  phrasing_ops: 2
  slug: mintlify-agent-api
- baseURL: https://api.mintlify.com
  baseurl_source: spec
  description: Export user feedback, conversations, and usage analytics.
  name: Mintlify Analytics API
  phrasing_intents:
  - id: getFeedback
    intent: Get user feedback
    question: What feedback have users left on my documentation?
  - id: getConversations
    intent: Get assistant conversations
    question: How many assistant conversations have users had with my docs?
  phrasing_ops: 2
  slug: mintlify-analytics-api
- baseURL: https://api.mintlify.com
  baseurl_source: spec
  description: Embeddable AI chat experience grounded in your documentation.
  name: Mintlify Assistant API
  phrasing_intents:
  - id: createAssistantMessage
    intent: Get an AI assistant response to a question
    question: How do I ask my documentation AI assistant a question?
  - id: searchDocs
    intent: Search a documentation site
    question: How do I search my documentation site for a term?
  phrasing_ops: 2
  slug: mintlify-assistant-api
- baseURL: https://api.mintlify.com
  baseurl_source: spec
  description: Trigger and monitor documentation deployment updates.
  name: Mintlify Update API
  phrasing_intents:
  - id: triggerUpdate
    intent: Trigger a documentation update
    question: How do I kick off a documentation rebuild for a project?
  - id: getUpdateStatus
    intent: Check a documentation update's status
    question: Has my documentation update finished?
  phrasing_ops: 2
  slug: mintlify-update-api
artifact_total: 42
collections:
- collection_type: postman
  name: Mintlify Agent API
  slug: postman-mintlify-agent-api
- collection_type: postman
  name: Mintlify Agent Analytics API
  slug: postman-mintlify-analytics-api
- collection_type: postman
  name: Mintlify Agent Assistant API
  slug: postman-mintlify-assistant-api
- collection_type: postman
  name: Mintlify Agent Update API
  slug: postman-mintlify-update-api
- collection_type: open
  name: Mintlify Agent API
  slug: open-mintlify-agent-api
- collection_type: open
  name: Mintlify Agent Analytics API
  slug: open-mintlify-analytics-api
- collection_type: open
  name: Mintlify Agent Assistant API
  slug: open-mintlify-assistant-api
- collection_type: open
  name: Mintlify Agent Update API
  slug: open-mintlify-update-api
- collection_type: open
  name: Mintlify API
  slug: open-mintlify
common:
- group: commercial
  href: https://artifacts.apis.io/mintlify/finops/mintlify-finops.yml
  title: ''
  type: FinOps
  url: finops/mintlify-finops.yml
- group: operate
  href: https://artifacts.apis.io/mintlify/rate-limits/mintlify-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mintlify-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mintlify/plans/mintlify-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mintlify-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mintlify/rules/mintlify-rules.yml
  title: ''
  type: Spectral
  url: rules/mintlify-rules.yml
- group: design
  href: https://artifacts.apis.io/mintlify/rules/mintlify-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/mintlify-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/mintlify/json-ld/mintlify-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mintlify-context.jsonld
- group: design
  href: https://artifacts.apis.io/mintlify/vocabulary/mintlify-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mintlify-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mintlify/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mintlify/data-model/mintlify-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mintlify-data-model.yml
- group: build
  href: https://artifacts.apis.io/mintlify/cli/mintlify-cli.yml
  title: ''
  type: CLI
  url: cli/mintlify-cli.yml
- group: operate
  href: https://artifacts.apis.io/mintlify/changelog/mintlify-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mintlify-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.mintlify.com/
- group: design
  href: https://artifacts.apis.io/mintlify/conformance/mintlify-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mintlify-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mintlify/llms/mintlify-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mintlify-llms.txt
- group: other
  href: https://artifacts.apis.io/mintlify/a2a/mintlify-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/mintlify-a2a.yml
- group: agent
  href: https://artifacts.apis.io/mintlify/mcp/mintlify-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mintlify-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mintlify/well-known/mintlify-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mintlify-well-known.yml
- group: other
  href: https://artifacts.apis.io/mintlify/hosts/mintlify-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mintlify-hosts.yml
- group: other
  href: https://artifacts.apis.io/mintlify/vendors/mintlify-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mintlify-vendors.yml
- group: operate
  title: ''
  type: Roadmap
  url: https://www.mintlify.com/roadmap
- group: docs
  title: ''
  type: APIReference
  url: https://www.mintlify.com/docs/reference/concepts
- group: other
  href: https://artifacts.apis.io/mintlify/vendor-facets/mintlify-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/mintlify-vendor-facets.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/mintlify/overview
- group: agent
  href: https://artifacts.apis.io/mintlify/agentic-access/mintlify-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mintlify-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mintlify/security/mintlify-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mintlify-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mintlify/security/mintlify-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mintlify-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mintlify/security/mintlify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mintlify-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mintlify/authentication/mintlify-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mintlify-authentication.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://www.mintlify.com/blog/skill-md
- group: company
  title: Mintlify - The Intelligent Documentation Platform
  type: Website
  url: https://www.mintlify.com/
- group: other
  title: Customers - Mintlify
  type: Customers
  url: https://www.mintlify.com/customers
- group: company
  title: Blog - Mintlify
  type: Blog
  url: https://www.mintlify.com/blog
- group: commercial
  title: Pricing - Mintlify
  type: Pricing
  url: https://www.mintlify.com/pricing
- group: docs
  title: Introduction - Mintlify Guides
  type: Guide
  url: https://www.mintlify.com/guides/introduction
- group: docs
  title: Introduction - Mintlify
  type: Documentation
  url: https://www.mintlify.com/docs/api/introduction
- group: operate
  title: Product updates - Mintlify
  type: ChangeLog
  url: https://www.mintlify.com/docs/changelog
- group: start
  title: Sign Up - Mintlify
  type: Signup
  url: https://dashboard.mintlify.com/signup
- group: start
  title: Login - Mintlify
  type: Login
  url: https://dashboard.mintlify.com/login
- group: start
  title: Quickstart - Mintlify
  type: GettingStarted
  url: https://www.mintlify.com/docs/quickstart
- group: operate
  title: Status - Mintlify
  type: StatusPage
  url: https://status.mintlify.com/
- group: build
  title: GitHub Organization - Mintlify
  type: GitHub
  url: https://github.com/mintlify
- group: company
  title: LinkedIn - Mintlify
  type: LinkedIn
  url: https://www.linkedin.com/company/mintlify/posts
- group: company
  title: Twitter - Mintlify
  type: Twitter
  url: https://x.com/mintlify
- group: commercial
  title: Privacy Policy - Mintlify
  type: PrivacyPolicy
  url: https://www.mintlify.com/legal/privacy
- group: commercial
  title: Terms of Service - Mintlify
  type: TermsOfService
  url: https://www.mintlify.com/legal/terms
- group: auth
  title: Security - Mintlify
  type: Security
  url: https://security.mintlify.com
- group: operate
  title: Support - Mintlify
  type: Support
  url: https://www.mintlify.com/docs/contact-support
- group: other
  title: Enterprise - Mintlify
  type: Enterprise
  url: https://www.mintlify.com/enterprise
- group: other
  title: Startups - Mintlify
  type: Startups
  url: https://www.mintlify.com/startups
- group: other
  title: Open Source Program - Mintlify
  type: OpenSource
  url: https://www.mintlify.com/oss-program
- group: operate
  title: Contact Sales - Mintlify
  type: SalesContact
  url: https://www.mintlify.com/contact/sales
- group: company
  title: Careers - Mintlify
  type: Careers
  url: https://www.mintlify.com/careers
- group: other
  title: Wall of Love - Mintlify
  type: Testimonials
  url: https://www.mintlify.com/wall-of-love
- group: operate
  title: Switch to Mintlify
  type: Migration
  url: https://www.mintlify.com/switch
- group: auth
  title: Responsible Disclosure - Mintlify
  type: ResponsibleDisclosure
  url: https://www.mintlify.com/security/responsible-disclosure
- group: learn
  title: YouTube - Mintlify
  type: YouTube
  url: https://www.youtube.com/@GetMintlify/videos
- group: agent
  title: LLMs.txt - Mintlify
  type: LlmsText
  url: https://www.mintlify.com/docs/llms.txt
- group: commercial
  href: https://artifacts.apis.io/mintlify/terms/mintlify-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mintlify-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mintlify/privacy/mintlify-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mintlify-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mintlify/eligibility/mintlify-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mintlify-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mintlify/ai-preferences/mintlify-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mintlify-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mintlify/data-license/mintlify-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mintlify-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mintlify/agent-traffic
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mintlify/mintlify-claude-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mintlify/codex-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mintlify/cursor-plugin
coverage:
  checked: '2026-10-11'
  detail: Access to the API specification requires authentication; the openapi.json endpoint redirects to a login page.
  evidence:
  - status: 307
    url: https://app.mintlify.com/openapi.json
  reason: sales-gate
  state: gated
created: '2026-01-05'
description: Mintlify is an AI-native intelligent documentation platform designed for the next generation of technical documentation, combining beautiful out-of-the-box design with advanced collaboration and AI capabilities.
finops:
- has_sources: true
  method: derived
  name: Mintlify Finops
  primary_unit: subscription
  service_category: ''
  slug: mintlify-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mintlify.png
json_schemas:
- name: AgentJobRequest
  property_count: 4
  slug: mintlify-agent-job-request
- name: AgentJob
  property_count: 7
  slug: mintlify-agent-job
- name: AgentJob
  property_count: 7
  slug: mintlify-agentjob
- name: AgentJobRequest
  property_count: 4
  slug: mintlify-agentjobrequest
- name: AssistantMessageRequest
  property_count: 4
  slug: mintlify-assistant-message-request
- name: AssistantMessageRequest
  property_count: 4
  slug: mintlify-assistantmessagerequest
- name: SearchRequest
  property_count: 4
  slug: mintlify-search-request
- name: SearchResult
  property_count: 3
  slug: mintlify-search-result
- name: SearchRequest
  property_count: 4
  slug: mintlify-searchrequest
- name: SearchResult
  property_count: 3
  slug: mintlify-searchresult
- name: UpdateStatus
  property_count: 8
  slug: mintlify-update-status
- name: UpdateStatus
  property_count: 8
  slug: mintlify-updatestatus
json_structures:
- name: Mintlify Structure
  property_count: 0
  slug: mintlify-structure
jsonld:
- class_count: 6
  name: Mintlify Context
  property_count: 26
  slug: mintlify-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.mintlify.com over HTTP.
  name: Mintlify MCP Server
  slug: mintlify
modified: '2026-05-30'
name: Mintlify
nav: Providers
network: true
overview: 'Mintlify publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Agent API, Analytics API, Assistant API, and 2 more. Tagged areas include Documentation, API Documentation, Developer Portal, MCP, and AI Assistant.


  The Mintlify catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Mintlify''s developer surface includes CLI, changelog, API reference, authentication, engineering blog, pricing, documentation, and 59 more developer resources.'
plans:
- name: Mintlify Plans Pricing
  plan_count: 3
  slug: mintlify-plans-pricing
- name: Mintlify Price Estimates
  plan_count: 0
  slug: mintlify-price-estimates
random_paper: 36
rate_limits:
- limit_count: 3
  name: Mintlify Rate Limits
  slug: mintlify-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Mintlify — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: mintlify-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Mintlify API Rules
  rule_count: 13
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 0
  slug: mintlify-rules
score:
  band: strong
  composite: 65.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.12
      facet: regulatory
      mean: 17.9
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.95
  coverage:
    artifact_dirs: 46
    catalog_earned: 79.0
    catalog_earned_first_party: 12.0
    catalog_gap: 36.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 31.8
    contract_quality: 62.8
    developer_ergonomics: 58.7
    discoverability: 66.7
    operational_transparency: 59.5
  previous_composite: 65.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mintlify/mintlify-2026-06-20T185606.png
security:
- kind: authentication
  name: Mintlify Authentication
  slug: mintlify-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Mintlify Domain Security
  slug: mintlify-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Mintlify Vulnerability Disclosure
  slug: mintlify-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Mintlify Trust Center
  slug: mintlify-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 2
skills:
- name: mintlify-create-agent-job
  slug: mintlify-create-agent-job
  url: https://artifacts.apis.io/mintlify/skills/mintlify-create-agent-job.md
- name: mintlify-update-documentation
  slug: mintlify-update-documentation
  url: https://artifacts.apis.io/mintlify/skills/mintlify-update-documentation.md
slug: mintlify
tags:
- Documentation
- API Documentation
- Developer Portal
- MCP
- AI Assistant
- Docs as Code
website: https://www.mintlify.com/
---
