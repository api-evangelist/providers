---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 34
  human_in_the_loop: 0
  name: GC AI Agentic Access
  operation_count: 58
  slug: gc-ai-agentic-access
  summary_line: 58 operations · 34 acting
api_count: 1
apis:
- baseURL: https://app.gc.ai/api/external/v1
  baseurl_source: declared
  description: AI chat completion endpoints
  name: GC AI Chat API
  phrasing_intents:
  - id: createChatCompletion
    intent: Send a message and get an AI chat response
    question: How do I send a prompt to GC AI and get a chat response back?
  - id: getAsyncJob
    intent: Check the status of an async chat job
    question: Has my chat completion job finished yet?
  - id: materializeChat
    intent: Make an API chat appear in chat history
    question: How do I surface an API-created chat into my chat history?
  - id: searchChats
    intent: Search my chat history
    question: Can I search my chats by title or meaning?
  phrasing_ops: 4
  slug: gc-ai-chat-api
- baseURL: https://app.gc.ai/api/external/v1
  baseurl_source: declared
  description: File upload and management endpoints
  name: GC AI Files API
  phrasing_intents:
  - id: uploadFile
    intent: Upload a file for processing and summarization
    question: How do I upload a PDF so GC AI can summarize it?
  - id: searchFiles
    intent: Search files across my files, shared or organization
    question: How do I find files by keyword across all my files?
  - id: getFileStatus
    intent: Check the status of an uploaded file
    question: Has the text extraction finished on a file I uploaded?
  - id: updateFile
    intent: Move a file to a different folder
    question: How do I move a file to another folder?
  - id: initiateUpload
    intent: Start a chunked upload for a large file
    question: How do I upload a file too large for one request?
  - id: uploadPart
    intent: Upload one part of a chunked upload
    question: How do I send the parts of a large file upload?
  - id: completeUpload
    intent: Finish a chunked upload and start processing
    question: How do I turn my uploaded parts into a file?
  - id: abortUpload
    intent: Cancel a chunked upload
    question: How do I discard an upload I started but never finished?
  phrasing_ops: 8
  slug: gc-ai-files-api
- baseURL: https://app.gc.ai/api/external/v1
  baseurl_source: declared
  description: Folder management endpoints
  name: GC AI Folders API
  phrasing_intents:
  - id: listFolders
    intent: List folders
    question: Which folders can I see in GC AI?
  - id: createFolder
    intent: Create a folder
    question: How do I create a folder to organize files?
  - id: getFolder
    intent: Get a folder
    question: What are the details of a folder?
  - id: updateFolder
    intent: Update a folder
    question: How do I rename a folder?
  - id: deleteFolder
    intent: Delete a folder
    question: How do I delete a folder?
  - id: listFolderChildren
    intent: List a folder's children
    question: What files and subfolders are inside a folder?
  phrasing_ops: 6
  slug: gc-ai-folders-api
- baseURL: https://app.gc.ai/api/external/v1
  baseurl_source: declared
  description: Playbook review endpoints
  name: GC AI Playbooks API
  phrasing_intents:
  - id: listPlaybooks
    intent: List playbooks
    question: Which playbooks can I see?
  - id: createPlaybook
    intent: Create a playbook
    question: How do I create a playbook to run checks on files?
  - id: getPlaybook
    intent: Get a playbook
    question: What checks and guide does a specific playbook contain?
  - id: updatePlaybook
    intent: Update a playbook's title, description or guide
    question: Can I change the title or description of an existing playbook?
  - id: deletePlaybook
    intent: Delete a playbook
    question: How do I soft-delete a playbook?
  - id: duplicatePlaybook
    intent: Copy a playbook
    question: Can I make a copy of a playbook to edit without touching the original?
  - id: runPlaybook
    intent: Run a playbook against files
    question: How do I run a playbook against uploaded files and get structured results?
  - id: listPlaybookChecks
    intent: List the checks in a playbook
    question: What checks are in a playbook and in what order?
  phrasing_ops: 13
  slug: gc-ai-playbooks-api
- baseURL: https://app.gc.ai/api/external/v1
  baseurl_source: declared
  description: Personal and company profile endpoints
  name: GC AI Profiles API
  phrasing_intents:
  - id: getMe
    intent: Identify the API caller
    question: Which organization and user does my API key belong to?
  - id: getMyProfile
    intent: Get my personal profile
    question: What role title and practice areas are set on my personal profile?
  - id: updateMyProfile
    intent: Update my personal profile
    question: How do I change the role title or practice areas on my profile?
  - id: getCompanyProfile
    intent: Get the company profile
    question: What industry and risk tolerance does the company profile set?
  - id: updateCompanyProfile
    intent: Update the company profile
    question: How do I change the company's industry or size?
  phrasing_ops: 5
  slug: gc-ai-profiles-api
- baseURL: https://app.gc.ai/api/external/v1
  baseurl_source: declared
  description: Project management endpoints
  name: GC AI Projects API
  phrasing_intents:
  - id: listProjects
    intent: List projects
    question: Which matters, deals or vendors have I created or been shared projects for?
  - id: createProject
    intent: Create a matter or deal project
    question: How do I group files and chats around a single deal or vendor?
  - id: getProject
    intent: Get a project's details
    question: What are the details and my access level for one project?
  - id: updateProject
    intent: Rename or edit a project
    question: Can I rename a project or change its description?
  - id: deleteProject
    intent: Delete a project
    question: How do I delete a matter project I no longer need?
  - id: attachFileToProject
    intent: Attach a file to a project
    question: How do I add an existing file to a project?
  - id: listProjectFiles
    intent: List files linked to a project
    question: Which files are attached to a project?
  - id: detachFileFromProject
    intent: Detach a file from a project
    question: How do I remove a file from a project without deleting it?
  phrasing_ops: 14
  slug: gc-ai-projects-api
- baseURL: https://app.gc.ai/api/external/v1
  baseurl_source: declared
  description: Skill library management endpoints
  name: GC AI Skills API
  phrasing_intents:
  - id: listSkills
    intent: List skills
    question: Which skills can I use in GC AI?
  - id: createSkill
    intent: Create a skill
    question: How do I create a new skill with my own instructions?
  - id: getSkill
    intent: Get a skill
    question: What instructions and files does a skill have?
  - id: updateSkill
    intent: Update a skill
    question: Can I change a skill's instructions or description?
  - id: deleteSkill
    intent: Delete a skill
    question: How do I delete a skill I no longer need?
  phrasing_ops: 5
  slug: gc-ai-skills-api
- baseURL: https://app.gc.ai/api/external/v1
  baseurl_source: declared
  description: Usage and credit/billing reporting endpoints
  name: GC AI Usage API
  phrasing_intents:
  - id: getCreditUsage
    intent: Get credit usage by operation and day
    question: How much has my organization spent on GC AI operations each day?
  - id: getUsage
    intent: Summarize usage by channel
    question: How much usage has my organization had through the web app, Word add-in and API?
  phrasing_ops: 2
  slug: gc-ai-usage-api
- baseURL: https://app.gc.ai/api/external/v1
  baseurl_source: declared
  description: Health check and connectivity endpoints
  name: GC AI Utility API
  phrasing_intents:
  - id: ping
    intent: Check API connectivity and key validity
    question: Is the GC AI API up and reachable?
  phrasing_ops: 1
  slug: gc-ai-utility-api
artifact_total: 30
collections:
- collection_type: open
  name: GC AI External Chat API
  slug: open-gc-ai-chat-api
- collection_type: open
  name: GC AI External Chat Files API
  slug: open-gc-ai-files-api
- collection_type: open
  name: GC AI External Chat Folders API
  slug: open-gc-ai-folders-api
- collection_type: open
  name: GC AI External Chat Playbooks API
  slug: open-gc-ai-playbooks-api
- collection_type: open
  name: GC AI External Chat Profiles API
  slug: open-gc-ai-profiles-api
- collection_type: open
  name: GC AI External Chat Projects API
  slug: open-gc-ai-projects-api
- collection_type: open
  name: GC AI External Chat Skills API
  slug: open-gc-ai-skills-api
- collection_type: open
  name: GC AI External Chat Usage API
  slug: open-gc-ai-usage-api
- collection_type: open
  name: GC AI External Chat Utility API
  slug: open-gc-ai-utility-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/gc-ai/overview
- group: commercial
  href: https://artifacts.apis.io/gc-ai/plans/gc-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gc-ai-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://gc.ai/rss.xml
- group: other
  href: https://artifacts.apis.io/gc-ai/capabilities/gc-ai-capability-edges.yml
  title: GC AI Business Capability Map
  type: CapabilityMap
  url: capabilities/gc-ai-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.gc.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gc.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.gc.ai/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.gc.ai/guides/getting-started/first-steps
- group: operate
  title: ''
  type: HelpCenter
  url: https://docs.gc.ai/
- group: operate
  title: ''
  type: Support
  url: mailto:support@gc.ai
- group: operate
  title: ''
  type: Community
  url: https://gc.ai/slack
- group: company
  title: ''
  type: Blog
  url: https://gc.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://gc.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.gc.ai/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gc.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gc.ai/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.gc.ai
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.gc.ai/changelog
- group: operate
  href: https://artifacts.apis.io/gc-ai/changelog/gc-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gc-ai-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.gc.ai/
- group: auth
  href: https://artifacts.apis.io/gc-ai/security/gc-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/gc-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/gc-ai/security/gc-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gc-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/gc-ai/authentication/gc-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gc-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/gc-ai/conventions/gc-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gc-ai-conventions.yml
- group: operate
  href: https://artifacts.apis.io/gc-ai/rate-limits/gc-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gc-ai-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/gc-ai/errors/gc-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gc-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gc-ai/lifecycle/gc-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gc-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gc-ai/data-model/gc-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gc-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/gc-ai/conformance/gc-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gc-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/gc-ai/overlays/gc-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gc-ai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/gc-ai/mcp/gc-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gc-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gc-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/gc-ai/well-known/gc-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gc-ai-well-known.yml
- group: agent
  href: https://artifacts.apis.io/gc-ai/llms/gc-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gc-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/gc-ai/agentic-access/gc-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gc-ai-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://gc.ai
- group: commercial
  href: https://artifacts.apis.io/gc-ai/terms/gc-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gc-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gc-ai/privacy/gc-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gc-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gc-ai/eligibility/gc-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gc-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gc-ai/ai-preferences/gc-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gc-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/gc-ai/data-license/gc-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gc-ai-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://gc.ai/.well-known/agent-skills/index.json
created: '2026-07-17'
description: GC AI is the AI platform for in-house legal teams, built by three-time General Counsel Cecilia Ziniti. It helps corporate counsel draft and review contracts, run reusable review Playbooks, conduct grounded legal research across 13M+ US court opinions, and work directly inside Microsoft Word. The GC AI External API (v1) gives programmatic access to chat completions, files, folders, projects, playbooks, and skills for workflow automation (Zapier, Make, n8n, or custom apps), and GC AI also operates an OAuth-protected Model Context Protocol (MCP) server. The platform is SOC 2 Type II, SOC 3, and GDPR compliant, with zero data-retention agreements with its model providers.
finops:
- has_sources: true
  method: derived
  name: GC AI Finops
  primary_unit: ''
  service_category: ''
  slug: gc-ai-finops
  template: true
image: https://framerusercontent.com/images/Zth3qSTP7QF72InJJ60jCoqi190.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.gc.ai over HTTP; 58 tools listed.
  name: GC AI MCP Server
  slug: gc-ai
modified: '2026-10-06'
name: GC AI
nav: Providers
network: true
overview: 'GC AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Chat API, Files API, Folders API, and 6 more. Tagged areas include Company, Legal, Legal AI, Contracts, and In-House Counsel.


  The GC AI catalog on APIs.io includes 1 Spectral governance ruleset.


  GC AI''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 35 more developer resources.'
plans:
- name: GC AI Plans Pricing
  plan_count: 0
  slug: gc-ai-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 2
  name: GC AI Rate Limits
  slug: gc-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: GC AI API Rules
  rule_count: 73
  severity_counts:
    error: 63
    hint: 0
    info: 2
    warn: 8
  slug: gc-ai-rules
score:
  band: strong
  composite: 54.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 15.1
      score: 23.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.83
  coverage:
    artifact_dirs: 37
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 61.4
    developer_ergonomics: 58.7
    discoverability: 75.0
    operational_transparency: 52.4
  previous_composite: 54.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gc-ai/gc-ai-2026-07-25T215510.png
security:
- kind: authentication
  name: GC AI Authentication
  slug: gc-ai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: GC AI Domain Security
  slug: gc-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: GC AI Trust Center
  slug: gc-ai-trust-center
  summary_line: SOC 2 Type 1, SOC 2 Type 2, SOC 3, GDPR
skill_count: 3
skills:
- name: Ask GC AI a question grounded in uploaded documents
  slug: gc-ai-ask-with-document-context
  url: https://artifacts.apis.io/gc-ai/skills/gc-ai-ask-with-document-context.md
- name: Organize a matter as a GC AI Project
  slug: gc-ai-organize-a-matter
  url: https://artifacts.apis.io/gc-ai/skills/gc-ai-organize-a-matter.md
- name: Review a contract with a GC AI Playbook
  slug: gc-ai-review-contract-with-playbook
  url: https://artifacts.apis.io/gc-ai/skills/gc-ai-review-contract-with-playbook.md
slug: gc-ai
tags:
- Company
- Legal
- Legal AI
- Contracts
- In-House Counsel
- Artificial Intelligence
- Document Review
- Enterprise
- MCP
website: https://gc.ai
---
