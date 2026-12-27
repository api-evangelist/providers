---
access_model:
  confidence: high
  label: Free tier, then self-serve checkout
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - authentication
  - https://www.exec.com/pricing
  - https://docs.exec.com/platform/plans
  trial: true
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Exec Agentic Access
  operation_count: 32
  slug: exec-agentic-access
  summary_line: 32 operations · 11 acting
api_count: 1
apis:
- baseURL: https://api.exec.com/rest/v1
  baseurl_source: declared
  description: The Collections API from Exec — 1 operation(s) for collections.
  name: Exec Collections API
  phrasing_intents:
  - id: listCollections
    intent: List scenario collections
    question: Which collections group my scenarios together?
  phrasing_ops: 1
  slug: exec-collections-api
- baseURL: https://api.exec.com/rest/v1
  baseurl_source: declared
  description: The Knowledge Hub - Folders API from Exec — 2 operation(s) for knowledge hub - folders.
  name: Exec Knowledge Hub - Folders API
  phrasing_intents:
  - id: listKnowledgeHubFolders
    intent: List Knowledge Hub folders
    question: What folders are in my Knowledge Hub workspace?
  - id: getKnowledgeHubFolder
    intent: Get a Knowledge Hub folder
    question: How do I look up one Knowledge Hub folder by its UUID?
  phrasing_ops: 2
  slug: exec-knowledge-hub-folders-api
- baseURL: https://api.exec.com/rest/v1
  baseurl_source: declared
  description: The Knowledge Hub - Pages API from Exec — 3 operation(s) for knowledge hub - pages.
  name: Exec Knowledge Hub - Pages API
  phrasing_intents:
  - id: listKnowledgeHubPages
    intent: List Knowledge Hub pages
    question: Which Knowledge Hub pages exist in my workspace?
  - id: createKnowledgeHubPage
    intent: Create a Knowledge Hub page
    question: How do I create a new Knowledge Hub page?
  - id: getKnowledgeHubPage
    intent: Get a Knowledge Hub page
    question: What is the published content of a Knowledge Hub page?
  - id: updateKnowledgeHubPage
    intent: Edit a Knowledge Hub page
    question: How do I change the content of a Knowledge Hub page?
  - id: replaceKnowledgeHubPage
    intent: Replace a Knowledge Hub page (PUT)
    question: Is there a PUT endpoint that overwrites a Knowledge Hub page?
  - id: archiveKnowledgeHubPage
    intent: Archive a Knowledge Hub page
    question: How do I archive a Knowledge Hub page?
  - id: listKnowledgeHubPageVersions
    intent: List a Knowledge Hub page's versions
    question: What is the version history of a Knowledge Hub page?
  phrasing_ops: 7
  slug: exec-knowledge-hub-pages-api
- baseURL: https://api.exec.com/rest/v1
  baseurl_source: declared
  description: The Knowledge Hub - Sources API from Exec — 2 operation(s) for knowledge hub - sources.
  name: Exec Knowledge Hub - Sources API
  phrasing_intents:
  - id: listKnowledgeHubSources
    intent: List Knowledge Hub sources
    question: Which URLs have I added to Knowledge Hub?
  - id: createKnowledgeHubSource
    intent: Add a URL to Knowledge Hub
    question: How do I add a web page to Knowledge Hub?
  - id: getKnowledgeHubSource
    intent: Get a Knowledge Hub source
    question: What text was extracted from a Knowledge Hub source?
  - id: deleteKnowledgeHubSource
    intent: Archive a Knowledge Hub source
    question: How do I remove a source from Knowledge Hub?
  phrasing_ops: 4
  slug: exec-knowledge-hub-sources-api
- baseURL: https://api.exec.com/rest/v1
  baseurl_source: declared
  description: The Scenario Studio API from Exec — 3 operation(s) for scenario studio.
  name: Exec Scenario Studio API
  phrasing_intents:
  - id: createScenarioStudioSession
    intent: Start an interactive scenario creation session
    question: How do I send a meeting prompt to the AI agent in Scenario Studio so the user can build a scenario interactively?
  - id: createScenarioJob
    intent: Create a background scenario creation job
    question: How do I generate a scenario asynchronously and get a webhook when it's done?
  - id: getScenarioJob
    intent: Check a scenario creation job
    question: Has my scenario job finished yet?
  - id: cancelScenarioJob
    intent: Cancel a scenario creation job
    question: How do I stop a scenario job that's still queued or processing?
  phrasing_ops: 4
  slug: exec-scenario-studio-api
- baseURL: https://api.exec.com/rest/v1
  baseurl_source: declared
  description: The Scenarios API from Exec — 6 operation(s) for scenarios.
  name: Exec Scenarios API
  phrasing_intents:
  - id: listAssignments
    intent: List scenario assignments
    question: Which users have been assigned a scenario to practice?
  - id: getScenarioAnalyticsSummary
    intent: Get a scenario's aggregate performance metrics
    question: What is the average best score and rank for a scenario?
  - id: getScenarioAnalyticsParticipants
    intent: Get per-user performance on a scenario
    question: How did each participant score on a scenario?
  - id: listScenarios
    intent: List scenarios in the workspace
    question: Which scenarios are in my workspace?
  - id: checkScenarioAccess
    intent: Check a user's access to a scenario
    question: Does a user have access to a specific scenario?
  - id: grantScenarioAccess
    intent: Grant a user access to a scenario
    question: How do I give a teammate access to a scenario?
  - id: assignScenario
    intent: Assign a scenario to a user
    question: How do I assign a scenario to a teammate as homework?
  phrasing_ops: 7
  slug: exec-scenarios-api
- baseURL: https://api.exec.com/rest/v1
  baseurl_source: declared
  description: The Sessions API from Exec — 2 operation(s) for sessions.
  name: Exec Sessions API
  phrasing_intents:
  - id: listSessions
    intent: List roleplay sessions
    question: How do I see every practice session a user has done?
  - id: getSession
    intent: Get a roleplay session
    question: What score and rank did a user get in one session?
  phrasing_ops: 2
  slug: exec-sessions-api
- baseURL: https://api.exec.com/rest/v1
  baseurl_source: declared
  description: The Skills API from Exec — 2 operation(s) for skills.
  name: Exec Skills API
  phrasing_intents:
  - id: listSkills
    intent: List skills in the workspace
    question: What skills are available for roleplay evaluation?
  - id: getSkillProficiency
    intent: Get a user's proficiency in a skill
    question: How proficient is a teammate in a specific skill?
  phrasing_ops: 2
  slug: exec-skills-api
- baseURL: https://api.exec.com/rest/v1
  baseurl_source: declared
  description: The Workspace API from Exec — 3 operation(s) for workspace.
  name: Exec Workspace API
  phrasing_intents:
  - id: getWorkspace
    intent: Get my workspace's info
    question: What is the name and region of my Exec workspace?
  - id: listWorkspaceMembers
    intent: List members of my workspace
    question: Who are the members of my workspace?
  - id: listWorkspaceGroups
    intent: List groups in my workspace
    question: What groups exist in my workspace?
  phrasing_ops: 3
  slug: exec-workspace-api
artifact_total: 32
asyncapis:
- description: ''
  name: Exec Webhooks
  slug: exec-webhooks
collections:
- collection_type: open
  name: Exec Collections API
  slug: open-exec-collections-api
- collection_type: open
  name: Exec Collections Knowledge Hub - Folders API
  slug: open-exec-knowledge-hub-folders-api
- collection_type: open
  name: Exec Collections Knowledge Hub - Pages API
  slug: open-exec-knowledge-hub-pages-api
- collection_type: open
  name: Exec Collections Knowledge Hub - Sources API
  slug: open-exec-knowledge-hub-sources-api
- collection_type: open
  name: Exec Collections Scenario Studio API
  slug: open-exec-scenario-studio-api
- collection_type: open
  name: Exec Collections Scenarios API
  slug: open-exec-scenarios-api
- collection_type: open
  name: Exec Collections Sessions API
  slug: open-exec-sessions-api
- collection_type: open
  name: Exec Collections Skills API
  slug: open-exec-skills-api
- collection_type: open
  name: Exec Collections Workspace API
  slug: open-exec-workspace-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/exec/overview
- group: other
  href: https://artifacts.apis.io/exec/capabilities/exec-capability-edges.yml
  title: Exec Business Capability Map
  type: CapabilityMap
  url: capabilities/exec-capability-edges.yml
- group: docs
  href: https://artifacts.apis.io/exec/openapi/_original/exec-openapi-original.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/exec-openapi-original.yml
- group: agent
  href: https://artifacts.apis.io/exec/agentic-access/exec-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/exec-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/exec/security/exec-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exec-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/exec/authentication/exec-authentication.yml
  title: ''
  type: Authentication
  url: authentication/exec-authentication.yml
- group: design
  href: https://artifacts.apis.io/exec/conventions/exec-conventions.yml
  title: ''
  type: Conventions
  url: conventions/exec-conventions.yml
- group: design
  href: https://artifacts.apis.io/exec/conventions/exec-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/exec-conventions.yml
- group: operate
  href: https://artifacts.apis.io/exec/rate-limits/exec-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/exec-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/exec/errors/exec-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/exec-error-codes.yml
- group: design
  href: https://artifacts.apis.io/exec/lifecycle/exec-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/exec-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.exec.com
- group: design
  href: https://artifacts.apis.io/exec/conformance/exec-conformance.yml
  title: ''
  type: Conformance
  url: conformance/exec-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.exec.com/enterprise-privacy
- group: auth
  title: ''
  type: TrustCenter
  url: https://app.vanta.com/exec.com/trust/j0xkhh5zesxvojinovqlpm
- group: design
  href: https://artifacts.apis.io/exec/data-model/exec-data-model.yml
  title: ''
  type: DataModel
  url: data-model/exec-data-model.yml
- group: other
  href: https://artifacts.apis.io/exec/overlays/exec-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/exec-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/exec/asyncapi/exec-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/exec-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/exec/mcp/exec-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/exec-mcp.yml
- group: build
  href: https://artifacts.apis.io/exec/mcp/exec-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/exec-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/exec/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/exec/components/exec-components.yml
  title: ''
  type: Components
  url: components/exec-components.yml
- group: commercial
  href: https://artifacts.apis.io/exec/plans/exec-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/exec-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/exec/llms/exec-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/exec-llms.txt
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.exec.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.exec.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.exec.com/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.exec.com/api-reference/quickstart
- group: operate
  title: ''
  type: Support
  url: https://docs.exec.com
- group: company
  title: ''
  type: Blog
  url: https://www.exec.com/news
- group: commercial
  title: ''
  type: Pricing
  url: https://www.exec.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.exec.com/start
- group: start
  title: ''
  type: Login
  url: https://www.exec.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.exec.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.exec.com/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://www.exec.com
- group: commercial
  href: https://artifacts.apis.io/exec/terms/exec-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/exec-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/exec/privacy/exec-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/exec-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/exec/compliance/exec-compliance.yml
  title: ''
  type: Attestations
  url: compliance/exec-compliance.yml
- group: other
  href: https://artifacts.apis.io/exec/eligibility/exec-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/exec-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/exec/ai-preferences/exec-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/exec-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/exec/data-license/exec-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/exec-data-license.yml
created: '2026-07-17'
description: 'Exec is an AI-powered roleplay and sales-training platform (exec.com) for practicing high-stakes conversations. Teams run voice-based AI roleplays, automatically score real calls, build structured programs and certifications, coach one-on-one, and manage training content in a Knowledge Hub. The Exec REST API gives programmatic access to a workspace: members and groups, scenarios and collections, roleplay sessions and analytics, skills and proficiency, Scenario Studio job creation, and Knowledge Hub pages and sources. Backed by a16z.'
finops:
- has_sources: true
  method: derived
  name: Exec Finops
  primary_unit: seat
  service_category: ''
  slug: exec-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/exec.png
layout: provider
modified: '2026-08-14'
name: Exec
nav: Providers
network: true
overview: 'Exec publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Collections API, Knowledge Hub - Folders API, Knowledge Hub - Pages API, and 6 more. Tagged areas include Company, Artificial Intelligence, Sales Enablement, Training, and Roleplay.


  The Exec catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Exec''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 35 more developer resources.'
plans:
- name: Exec Plans Pricing
  plan_count: 4
  slug: exec-plans-pricing
- name: Exec Price Estimates
  plan_count: 0
  slug: exec-price-estimates
random_paper: 21
rate_limits:
- limit_count: 3
  name: Exec Rate Limits
  slug: exec-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Exec API Rules
  rule_count: 62
  severity_counts:
    error: 51
    hint: 0
    info: 3
    warn: 8
  slug: exec-rules
score:
  band: exemplar
  composite: 69.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 18.4
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 65.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.44
  coverage:
    artifact_dirs: 40
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 31.8
    contract_quality: 67.0
    developer_ergonomics: 64.0
    discoverability: 73.2
    operational_transparency: 47.6
  previous_composite: 69.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Education & Research
    regime_id: education
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/exec/exec-2026-07-25T213855.png
security:
- kind: authentication
  name: Exec Authentication
  slug: exec-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Exec Domain Security
  slug: exec-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Exec Trust Center
  slug: exec-trust-center
  summary_line: SOC 2 Type II, SOC 3
skill_count: 4
skills:
- name: Assign a scenario and track team performance
  slug: exec-assign-and-track
  url: https://artifacts.apis.io/exec/skills/exec-assign-and-track.md
- name: Create an AI roleplay scenario with Exec Scenario Studio
  slug: exec-create-scenario
  url: https://artifacts.apis.io/exec/skills/exec-create-scenario.md
- name: Manage Knowledge Hub pages and sources
  slug: exec-knowledge-hub
  url: https://artifacts.apis.io/exec/skills/exec-knowledge-hub.md
- name: Exec
  slug: exec-provider-skill
  url: https://artifacts.apis.io/exec/skills/exec-provider-skill.md
slug: exec
tags:
- Company
- Artificial Intelligence
- Sales Enablement
- Training
- Roleplay
- Coaching
- Learning
- Knowledge Management
- LMS
website: https://www.exec.com
---
