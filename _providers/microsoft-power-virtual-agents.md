---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 24.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Microsoft Power Virtual Agents Agentic Access
  operation_count: 6
  slug: microsoft-power-virtual-agents-agentic-access
  summary_line: 6 operations · 4 acting
api_count: 4
apis:
- description: The Copilot Studio Direct Line API enables custom applications to communicate with bots built in Microsoft Copilot Studio (formerly Power Virtual Agents). It provides REST endpoints for starting conve
  name: Copilot Studio Direct Line API
  slug: direct-line-api
- description: The Copilot Studio management capabilities enable programmatic configuration and deployment of conversational AI agents. Developers can manage topics, entities, authentication settings, and channel co
  name: Copilot Studio Bot Management API
  slug: bot-management-api
- baseURL: https://directline.botframework.com/
  baseurl_source: declared
  description: The Conversations API from Microsoft Power Virtual Agents — 3 operation(s) for conversations.
  name: Microsoft Power Virtual Agents Conversations API
  slug: microsoft-power-virtual-agents-conversations-api
- baseURL: https://directline.botframework.com/
  baseurl_source: declared
  description: The Tokens API from Microsoft Power Virtual Agents — 2 operation(s) for tokens.
  name: Microsoft Power Virtual Agents Tokens API
  slug: microsoft-power-virtual-agents-tokens-api
artifact_total: 21
collections:
- collection_type: open
  name: Microsoft Copilot Studio Direct Line Conversations API
  slug: open-microsoft-power-virtual-agents-conversations-api
- collection_type: open
  name: Microsoft Copilot Studio Direct Line Conversations Tokens API
  slug: open-microsoft-power-virtual-agents-tokens-api
- collection_type: open
  name: Microsoft Copilot Studio Direct Line API
  slug: open-microsoft-power-virtual-agents
common:
- group: design
  href: https://artifacts.apis.io/microsoft-power-virtual-agents/rules/microsoft-power-virtual-agents-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-power-virtual-agents-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-power-virtual-agents/json-ld/microsoft-power-virtual-agents-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-power-virtual-agents-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-power-virtual-agents/vocabulary/microsoft-power-virtual-agents-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-power-virtual-agents-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-power-virtual-agents/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/microsoft-power-virtual-agents/data-model/microsoft-power-virtual-agents-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-power-virtual-agents-data-model.yml
- group: design
  href: https://artifacts.apis.io/microsoft-power-virtual-agents/conventions/microsoft-power-virtual-agents-conventions.yml
  title: ''
  type: Conventions
  url: conventions/microsoft-power-virtual-agents-conventions.yml
- group: design
  href: https://artifacts.apis.io/microsoft-power-virtual-agents/lifecycle/microsoft-power-virtual-agents-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/microsoft-power-virtual-agents-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/microsoft-power-virtual-agents/conformance/microsoft-power-virtual-agents-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-power-virtual-agents-conformance.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-power-virtual-agents/llms/microsoft-power-virtual-agents-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-power-virtual-agents-llms.txt
- group: auth
  href: https://artifacts.apis.io/microsoft-power-virtual-agents/well-known/microsoft-power-virtual-agents-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-power-virtual-agents-security.txt
- group: agent
  href: https://artifacts.apis.io/microsoft-power-virtual-agents/well-known/microsoft-power-virtual-agents-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-power-virtual-agents-well-known.yml
- group: other
  href: https://artifacts.apis.io/microsoft-power-virtual-agents/hosts/microsoft-power-virtual-agents-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-power-virtual-agents-hosts.yml
- group: other
  href: https://artifacts.apis.io/microsoft-power-virtual-agents/vendors/microsoft-power-virtual-agents-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-power-virtual-agents-vendors.yml
- group: build
  href: https://artifacts.apis.io/microsoft-power-virtual-agents/packages/microsoft-power-virtual-agents-packages.yml
  title: ''
  type: SDKs
  url: packages/microsoft-power-virtual-agents-packages.yml
- group: build
  href: https://artifacts.apis.io/microsoft-power-virtual-agents/packages/microsoft-power-virtual-agents-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-power-virtual-agents-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: operate
  title: ''
  type: Roadmap
  url: https://www.microsoft.com/en-us/microsoft-365/roadmap
- group: other
  title: ''
  type: Leadership
  url: https://news.microsoft.com/leadership
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.microsoft.com/en-us/changelog
- group: commercial
  href: https://artifacts.apis.io/microsoft-power-virtual-agents/plans/microsoft-power-virtual-agents-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-power-virtual-agents-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-power-virtual-agents/rate-limits/microsoft-power-virtual-agents-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-power-virtual-agents-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-power-virtual-agents/finops/microsoft-power-virtual-agents-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-power-virtual-agents-finops.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-power-virtual-agents/agentic-access/microsoft-power-virtual-agents-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-power-virtual-agents-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-power-virtual-agents/security/microsoft-power-virtual-agents-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/microsoft-power-virtual-agents-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-power-virtual-agents/security/microsoft-power-virtual-agents-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-power-virtual-agents-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-power-virtual-agents/authentication/microsoft-power-virtual-agents-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-power-virtual-agents-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/microsoft
- group: start
  title: ''
  type: Portal
  url: https://copilotstudio.microsoft.com/
- group: company
  title: ''
  type: Website
  url: https://www.microsoft.com/en-us/microsoft-copilot/microsoft-copilot-studio
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/microsoft-copilot-studio/
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/microsoft-copilot-studio/fundamentals-get-started
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.microsoft.com/en-us/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: operate
  title: ''
  type: Support
  url: https://support.microsoft.com/
- group: operate
  title: ''
  type: Community
  url: https://community.powerplatform.com/forums/thread/?threadid=7de87c01-da4e-ef11-9f89-7c1e52206d8b
- group: build
  title: ''
  type: Integrations
  url: https://www.microsoft.com/en-us/marketplace
- group: company
  title: ''
  type: Blog
  url: https://techcommunity.microsoft.com/t5/s/gxcuf89792/rss/board?board.id=copilot-studio-blog
- group: commercial
  href: https://artifacts.apis.io/microsoft-power-virtual-agents/terms/microsoft-power-virtual-agents-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/microsoft-power-virtual-agents-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/microsoft-power-virtual-agents/privacy/microsoft-power-virtual-agents-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/microsoft-power-virtual-agents-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/microsoft-power-virtual-agents/eligibility/microsoft-power-virtual-agents-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/microsoft-power-virtual-agents-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/microsoft-power-virtual-agents/ai-preferences/microsoft-power-virtual-agents-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/microsoft-power-virtual-agents-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-power-virtual-agents/data-license/microsoft-power-virtual-agents-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/microsoft-power-virtual-agents-data-license.yml
created: '2024-01-01'
description: Microsoft Power Virtual Agents, now Microsoft Copilot Studio, is Microsoft's low-code platform for building AI agents and conversational chatbots inside the Power Platform. Agents are connected to custom applications through the Bot Framework Direct Line 3.0 API at directline.botframework.com, using tokens issued by the agent, and are governed by per-Dataverse-environment request quotas and Copilot Credits billing.
finops:
- has_sources: false
  method: generated
  name: Microsoft Power Virtual Agents Finops
  primary_unit: request
  service_category: API
  slug: microsoft-power-virtual-agents-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/microsoft-power-virtual-agents.png
json_schemas:
- name: Activity
  property_count: 5
  slug: microsoft-power-virtual-agents-activity
- name: ActivitySet
  property_count: 2
  slug: microsoft-power-virtual-agents-activity-set
- name: Conversation
  property_count: 5
  slug: microsoft-power-virtual-agents-conversation
- name: TokenResponse
  property_count: 3
  slug: microsoft-power-virtual-agents-token-response
jsonld:
- class_count: 4
  name: Microsoft Power Virtual Agents Context
  property_count: 12
  slug: microsoft-power-virtual-agents-context
layout: provider
modified: '2026-11-12'
name: Microsoft Power Virtual Agents
nav: Providers
network: true
overview: 'Microsoft Power Virtual Agents is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Conversations API, Tokens API, and 2 more. Tagged areas include Chatbots, Conversational AI, Copilot Studio, Microsoft, and Direct Line.


  The Microsoft Power Virtual Agents catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Microsoft Power Virtual Agents'' developer surface includes changelog, authentication, developer portal, documentation, getting-started guide, support, engineering blog, and 35 more developer resources.'
plans:
- name: Microsoft Power Virtual Agents Plans Pricing
  plan_count: 3
  slug: microsoft-power-virtual-agents-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 7
  name: Microsoft Power Virtual Agents Rate Limits
  slug: microsoft-power-virtual-agents-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Microsoft Power Virtual Agents API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: microsoft-power-virtual-agents-rules
score:
  band: strong
  composite: 59.6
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
    base: 58.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.63
  coverage:
    artifact_dirs: 34
    catalog_earned: 81.8
    catalog_earned_first_party: 24.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 65.3
    developer_ergonomics: 57.6
    discoverability: 82.1
    operational_transparency: 61.9
  previous_composite: 59.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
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
screenshot: https://apis.io/screenshots/microsoft-power-virtual-agents/microsoft-power-virtual-agents-2026-06-20T185526.png
security:
- kind: authentication
  name: Microsoft Power Virtual Agents Authentication
  slug: microsoft-power-virtual-agents-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Microsoft Power Virtual Agents Domain Security
  slug: microsoft-power-virtual-agents-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Microsoft Power Virtual Agents Vulnerability Disclosure
  slug: microsoft-power-virtual-agents-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: converse-with-agent
  slug: microsoft-power-virtual-agents-converse-with-agent
  url: https://artifacts.apis.io/microsoft-power-virtual-agents/skills/microsoft-power-virtual-agents-converse-with-agent.md
slug: microsoft-power-virtual-agents
tags:
- Chatbots
- Conversational AI
- Copilot Studio
- Microsoft
- Direct Line
- Bot Framework
- Low-Code
website: https://www.microsoft.com/en-us/microsoft-copilot/microsoft-copilot-studio
---
