---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 2
  name: AwrAiter Agentic Access
  operation_count: 66
  slug: awraiter-ai-agentic-access
  summary_line: 66 operations · 27 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://awraiter.ai
  baseurl_source: declared
  description: Self-description.
  name: AwrAiter Catalog API
  slug: awraiter-ai-catalog-api
- baseURL: https://awraiter.ai
  baseurl_source: declared
  description: Tools that change nothing.
  name: AwrAiter Read API
  slug: awraiter-ai-read-api
- baseURL: https://awraiter.ai
  baseurl_source: declared
  description: Tools that create, change or schedule something.
  name: AwrAiter Write API
  slug: awraiter-ai-write-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/awraiter-ai/agentic-access/awraiter-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/awraiter-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/awraiter-ai/rules/awraiter-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/awraiter-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/awraiter-ai/json-ld/awraiter-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/awraiter-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/awraiter-ai/vocabulary/awraiter-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/awraiter-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/awraiter-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/awraiter-ai/data-model/awraiter-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/awraiter-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/awraiter-ai/errors/awraiter-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/awraiter-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/awraiter-ai/conformance/awraiter-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/awraiter-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/awraiter-ai/llms/awraiter-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/awraiter-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/awraiter-ai/mcp/awraiter-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/awraiter-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/awraiter-ai/mcp/awraiter-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/awraiter-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/awraiter-ai/well-known/awraiter-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/awraiter-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/awraiter-ai/hosts/awraiter-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/awraiter-ai-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://awraiter.ai/login
- group: auth
  href: https://artifacts.apis.io/awraiter-ai/security/awraiter-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/awraiter-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://awraiter.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://awraiter.ai/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://awraiter.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://awraiter.ai/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://awraiter.ai/legal/privacy
- group: operate
  title: ''
  type: Support
  url: https://awraiter.ai/support/
- group: other
  href: https://artifacts.apis.io/awraiter-ai/privacy/awraiter-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/awraiter-ai-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/awraiter-ai/terms/awraiter-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/awraiter-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/awraiter-ai/eligibility/awraiter-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/awraiter-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/awraiter-ai/ai-preferences/awraiter-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/awraiter-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/awraiter-ai/data-license/awraiter-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/awraiter-ai-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://awraiter.ai/openapi.json
  - status: 401
    url: https://awraiter.ai/mcp
  - status: 200
    url: https://awraiter.ai/
  reason: partner-login
  state: gated
created: '2026-11-02'
description: Awraiter AI (AwrAiter) provides a SaaS platform for managing Telegram channels. It offers a unified panel where users can plan weekly content, schedule posts, and view analytics. The service supports multiple channels, AI-powered content generation via ChatGPT and Claude, and team collaboration features. Free tier includes one channel, with paid plans starting at €9 per month for additional channels and advanced analytics.
image: https://awraiter.ai/og-en.png
json_schemas:
- name: ApplyDraftEmojiReplacementsInput
  property_count: 7
  slug: awraiter-ai-apply-draft-emoji-replacements-input
- name: CreatePollInput
  property_count: 5
  slug: awraiter-ai-create-poll-input
- name: CreatePostFromTextInput
  property_count: 10
  slug: awraiter-ai-create-post-from-text-input
- name: CreateReportInput
  property_count: 10
  slug: awraiter-ai-create-report-input
- name: PreviewDraftEmojiReplacementsInput
  property_count: 4
  slug: awraiter-ai-preview-draft-emoji-replacements-input
- name: SetAutopilotPolicyInput
  property_count: 3
  slug: awraiter-ai-set-autopilot-policy-input
- name: ToolCatalog
  property_count: 2
  slug: awraiter-ai-tool-catalog
jsonld:
- class_count: 91
  name: Awraiter Ai Context
  property_count: 92
  slug: awraiter-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at awraiter.ai.
  name: AwrAiter MCP Server
  slug: awraiter-ai-mcp-yml
modified: '2026-11-02'
name: AwrAiter
nav: Providers
network: true
overview: 'AwrAiter publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Catalog API, Read API, and Write API. Tagged areas include Telegram, Content Planning, Analytics, AI Integration, and Software-as-a-Service.


  The AwrAiter catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AwrAiter''s developer surface includes documentation, pricing, support, and 23 more developer resources.'
plans:
- name: AwrAiter Plans Pricing
  plan_count: 0
  slug: awraiter-ai-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: AwrAiter Rate Limits
  slug: awraiter-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: AwrAiter API Rules
  rule_count: 60
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 6
  slug: awraiter-ai-rules
score:
  band: developing
  composite: 40.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 38.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.99
  coverage:
    artifact_dirs: 35
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 71.5
    developer_ergonomics: 10.9
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/awraiter-ai/awraiter-ai-2026-12-08T193531.png
security:
- kind: authentication
  name: AwrAiter Authentication
  slug: awraiter-ai-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: AwrAiter Domain Security
  slug: awraiter-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: list-tools
  slug: awraiter-ai-list-tools-skill
  url: https://artifacts.apis.io/awraiter-ai/skills/awraiter-ai-list-tools-skill.md
slug: awraiter-ai
tags:
- Telegram
- Content Planning
- Analytics
- AI Integration
- Software-as-a-Service
website: https://awraiter.ai/
---
