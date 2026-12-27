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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Cursor Agentic Access
  operation_count: 17
  slug: cursor-agentic-access
  summary_line: 17 operations · 9 acting
api_count: 1
apis:
- description: 'Programmatic access to team data: members, usage metrics, spending, repository blocklists, daily/filtered usage events. Available to Enterprise teams. Uses HTTP Basic auth with API key as username.'
  name: Cursor Admin API
  slug: admin
- description: Usage insights, AI metrics, and model usage stats for Enterprise teams.
  name: Cursor Analytics API
  slug: analytics
- description: Track AI-generated code at the commit level for Enterprise teams.
  name: Cursor AI Code Tracking API
  slug: ai-code-tracking
- description: Create and manage AI coding agents in the cloud. Beta, available across all plans.
  name: Cursor Cloud Agents API
  slug: cloud-agents
- baseURL: https://api.cursor.com
  baseurl_source: declared
  description: Retrieve security and configuration audit events
  name: Cursor Audit Logs API
  phrasing_intents:
  - id: getAuditLogs
    intent: Get team audit log events
    question: Who changed settings or deleted members on my team recently?
  phrasing_ops: 1
  slug: cursor-audit-logs-api
- baseURL: https://api.cursor.com
  baseurl_source: declared
  description: Billing groups for cost allocation
  name: Cursor Groups API
  phrasing_intents:
  - id: listGroups
    intent: List billing groups
    question: Which billing groups exist in my team?
  - id: createGroup
    intent: Create a billing group
    question: How do I create a new billing group for a team subset?
  - id: getGroup
    intent: Get a billing group
    question: What are the details of one billing group?
  - id: updateGroup
    intent: Rename a billing group
    question: Can I rename an existing billing group?
  - id: deleteGroup
    intent: Delete a billing group
    question: How do I delete a billing group I no longer use?
  - id: addGroupMembers
    intent: Add members to a billing group
    question: How do I add users to an existing billing group?
  - id: removeGroupMembers
    intent: Remove members from a billing group
    question: How do I take users out of a billing group?
  phrasing_ops: 7
  slug: cursor-groups-api
- baseURL: https://api.cursor.com
  baseurl_source: declared
  description: Manage team members
  name: Cursor Members API
  phrasing_intents:
  - id: getTeamMembers
    intent: List team members
    question: Who are the members of my Cursor team?
  - id: removeTeamMember
    intent: Offboard a team member
    question: How do I offboard a user from my Cursor team?
  phrasing_ops: 2
  slug: cursor-members-api
- baseURL: https://api.cursor.com
  baseurl_source: declared
  description: Repository indexing blocklist configuration
  name: Cursor Repo Blocklists API
  phrasing_intents:
  - id: getRepoBlocklists
    intent: List blocked repositories
    question: Which repositories are currently blocked from indexing?
  - id: upsertRepoBlocklists
    intent: Block or unblock repositories
    question: How do I block a repository from being indexed?
  - id: deleteRepoBlocklist
    intent: Remove a repository from the blocklist
    question: How do I unblock a single repository?
  phrasing_ops: 3
  slug: cursor-repo-blocklists-api
- baseURL: https://api.cursor.com
  baseurl_source: declared
  description: Spending data and per-user spend limits
  name: Cursor Spend API
  phrasing_intents:
  - id: setUserSpendLimit
    intent: Set a user's spend cap
    question: How do I cap how much one team member can spend on Cursor?
  - id: getSpend
    intent: Get per-user spending
    question: How much has each team member spent this billing cycle?
  phrasing_ops: 2
  slug: cursor-spend-api
- baseURL: https://api.cursor.com
  baseurl_source: declared
  description: Daily usage and granular usage event data
  name: Cursor Usage API
  phrasing_intents:
  - id: getDailyUsageData
    intent: Get daily usage metrics
    question: How many lines did my team add and delete each day?
  - id: getFilteredUsageEvents
    intent: Get granular usage events
    question: How many tokens did a specific user consume each day?
  phrasing_ops: 2
  slug: cursor-usage-api
artifact_total: 38
asyncapis:
- description: ''
  name: Cursor Webhooks
  slug: cursor-webhooks
collections:
- collection_type: open
  name: Cursor Admin API
  slug: open-cursor-admin-api
- collection_type: open
  name: Cursor Admin Audit Logs API
  slug: open-cursor-audit-logs-api
- collection_type: open
  name: Cursor Admin Audit Logs Groups API
  slug: open-cursor-groups-api
- collection_type: open
  name: Cursor Admin Audit Logs Members API
  slug: open-cursor-members-api
- collection_type: open
  name: Cursor Admin Audit Logs Repo Blocklists API
  slug: open-cursor-repo-blocklists-api
- collection_type: open
  name: Cursor Admin Audit Logs Spend API
  slug: open-cursor-spend-api
- collection_type: open
  name: Cursor Admin Audit Logs Usage API
  slug: open-cursor-usage-api
common:
- group: other
  href: https://artifacts.apis.io/cursor/capabilities/cursor-capability-edges.yml
  title: Cursor Business Capability Map
  type: CapabilityMap
  url: capabilities/cursor-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/cursor/rules/cursor-rules.yml
  title: ''
  type: Spectral
  url: rules/cursor-rules.yml
- group: design
  href: https://artifacts.apis.io/cursor/rules/cursor-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/cursor-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/cursor/rules/cursor-admin-api-rules.yml
  title: ''
  type: Spectral
  url: rules/cursor-admin-api-rules.yml
- group: design
  href: https://artifacts.apis.io/cursor/json-ld/cursor-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cursor-context.jsonld
- group: design
  href: https://artifacts.apis.io/cursor/vocabulary/cursor-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cursor-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cursor/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cursor/asyncapi/cursor-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cursor-webhooks.yml
- group: design
  href: https://artifacts.apis.io/cursor/data-model/cursor-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cursor-data-model.yml
- group: operate
  href: https://artifacts.apis.io/cursor/changelog/cursor-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cursor-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://cursor.com/security
- group: auth
  href: https://artifacts.apis.io/cursor/security/cursor-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/cursor-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/cursor/conformance/cursor-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cursor-conformance.yml
- group: other
  href: https://artifacts.apis.io/cursor/overlays/cursor-audit-logs-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cursor-audit-logs-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cursor/llms/cursor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cursor-llms.txt
- group: auth
  href: https://artifacts.apis.io/cursor/well-known/cursor-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cursor-status-security.txt
- group: auth
  href: https://artifacts.apis.io/cursor/well-known/cursor-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cursor-security.txt
- group: agent
  href: https://artifacts.apis.io/cursor/well-known/cursor-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cursor-well-known.yml
- group: other
  href: https://artifacts.apis.io/cursor/hosts/cursor-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cursor-hosts.yml
- group: other
  href: https://artifacts.apis.io/cursor/vendors/cursor-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cursor-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cursor.com/en-US/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://cursor.com/help
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cursor.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cursor.com/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://cursor.com/docs/get-started/quickstart
- group: auth
  href: https://artifacts.apis.io/cursor/security/cursor-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cursor-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/cursor/agentic-access/cursor-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cursor-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cursor/security/cursor-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cursor-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cursor/security/cursor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cursor-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cursor/authentication/cursor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cursor-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cursor
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cursorai
- group: company
  title: ''
  type: Website
  url: https://cursor.com/
- group: docs
  title: ''
  type: Documentation
  url: https://cursor.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://cursor.com/pricing
- group: commercial
  href: https://artifacts.apis.io/cursor/plans/cursor-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cursor-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cursor/rate-limits/cursor-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cursor-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cursor/finops/cursor-finops.yml
  title: ''
  type: FinOps
  url: finops/cursor-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://cursor.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://cursor.com/blog
- group: commercial
  href: https://artifacts.apis.io/cursor/terms/cursor-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cursor-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cursor/privacy/cursor-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cursor-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cursor/compliance/cursor-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cursor-compliance.yml
- group: other
  href: https://artifacts.apis.io/cursor/eligibility/cursor-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cursor-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cursor/ai-preferences/cursor-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cursor-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cursor/data-license/cursor-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cursor-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cursor/plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cursor/community-plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cursor/plugin-template
created: '2026-05-08'
description: 'Cursor is an AI-first code editor by Anysphere, forked from VS Code, with deep AI integration: agentic edits, codebase chat, autocomplete, and tab-completion. Offers a hosted plan with model access and team management. Cursor exposes a public Admin API, Analytics API, AI Code Tracking API, Cloud Agents API, and a TypeScript SDK.'
finops:
- has_sources: true
  method: derived
  name: Cursor Finops
  primary_unit: user
  service_category: ''
  slug: cursor-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cursor.png
json_schemas:
- name: Cursor Audit Event
  property_count: 6
  slug: cursor-audit-event
- name: Cursor Daily Usage Record
  property_count: 7
  slug: cursor-daily-usage
- name: Cursor Team Member
  property_count: 5
  slug: cursor-member
- name: UserSpend
  property_count: 4
  slug: cursor-user-spend
jsonld:
- class_count: 25
  name: Cursor Context
  property_count: 0
  slug: cursor-context
layout: provider
modified: '2026-05-19'
name: Cursor
nav: Providers
network: true
overview: 'Cursor publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Audit Logs API, Groups API, Members API, and 7 more. Tagged areas include Artificial Intelligence, Developer Tools, Code Editor, Agents, and IDE.


  The Cursor catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Cursor''s developer surface includes changelog, support, getting-started guide, authentication, documentation, pricing, engineering blog, and 42 more developer resources.'
plans:
- name: Cursor Plans Pricing
  plan_count: 4
  slug: cursor-plans-pricing
- name: Cursor Price Estimates
  plan_count: 0
  slug: cursor-price-estimates
random_paper: 30
rate_limits:
- limit_count: 1
  name: Cursor Rate Limits
  slug: cursor-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: Cursor — admin api rules
  rule_count: 6
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 3
  slug: cursor-admin-api-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Cursor — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: cursor-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Cursor API Rules
  rule_count: 13
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 1
  slug: cursor-rules
score:
  band: strong
  composite: 58.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.66
      facet: regulatory
      mean: 15.1
      score: 26.2
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 55.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.69
  coverage:
    artifact_dirs: 43
    catalog_earned: 76.4
    catalog_earned_first_party: 12.0
    catalog_gap: 38.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 31.8
    contract_quality: 64.4
    developer_ergonomics: 41.3
    discoverability: 83.9
    operational_transparency: 47.6
  previous_composite: 58.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/cursor/cursor-2026-06-20T175349.png
security:
- kind: authentication
  name: Cursor Authentication
  slug: cursor-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Cursor Domain Security
  slug: cursor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cursor Vulnerability Disclosure
  slug: cursor-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Cursor Trust Center
  slug: cursor-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 3
skills:
- name: cursor-manage-repo-blocklists
  slug: cursor-manage-repo-blocklists
  url: https://artifacts.apis.io/cursor/skills/cursor-manage-repo-blocklists.md
- name: cursor-remove-team-member
  slug: cursor-remove-team-member
  url: https://artifacts.apis.io/cursor/skills/cursor-remove-team-member.md
- name: cursor-spend-management
  slug: cursor-spend-management
  url: https://artifacts.apis.io/cursor/skills/cursor-spend-management.md
slug: cursor
tags:
- Artificial Intelligence
- Developer Tools
- Code Editor
- Agents
- IDE
- Cloud Agents
website: https://cursor.com/
---
