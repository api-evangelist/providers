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
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 58.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Rose Agentic Access
  operation_count: 1
  slug: userose-ai-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: 'Remote MCP server (streamable HTTP, no key) for Rose''s own website agent: ask_sales_agent plus focused tools for integrations, migration, implementation timelines and competitor comparisons, and list_'
  name: Rose Website Agent MCP Server
  slug: rose-website-agent-mcp
- description: Outbound webhooks that POST identified accounts, identified visitors and scheduled Conversations/Accounts exports as JSON to a customer endpoint, signed with X-Webhook-Signature (HMAC-SHA256).
  name: Rose Webhooks
  slug: rose-webhooks
- baseURL: https://ask.userose.ai
  baseurl_source: declared
  description: The Ask API from Rose, for ask.
  name: Rose Ask API
  slug: userose-ai-ask-api
artifact_total: 13
asyncapis:
- description: ''
  name: Userose Ai Webhooks
  slug: userose-ai-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/userose-ai/agentic-access/userose-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/userose-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/userose-ai/rate-limits/userose-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/userose-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/userose-ai/plans/userose-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/userose-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/userose-ai/rules/userose-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/userose-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/userose-ai/json-ld/userose-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/userose-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/userose-ai/vocabulary/userose-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/userose-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/userose-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/userose-ai/asyncapi/userose-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/userose-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/userose-ai/data-model/userose-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/userose-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/userose-ai/components/userose-ai-components.yml
  title: ''
  type: Components
  url: components/userose-ai-components.yml
- group: operate
  href: https://artifacts.apis.io/userose-ai/changelog/userose-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/userose-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/userose-ai/conventions/userose-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/userose-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/userose-ai/authentication/userose-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/userose-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/userose-ai/errors/userose-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/userose-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/userose-ai/conformance/userose-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/userose-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/userose-ai/llms/userose-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/userose-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/userose-ai/a2a/userose-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/userose-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/userose-ai/well-known/userose-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/userose-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/userose-ai/hosts/userose-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/userose-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/userose-ai/integrations/userose-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/userose-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/userose-ai/vendors/userose-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/userose-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/userose-ai/packages/userose-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/userose-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/userose-ai/packages/userose-ai-packages.yml
  title: ''
  type: Packages
  url: packages/userose-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/userose-ai/security/userose-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/userose-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://userose.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://app.userose.ai/documentation/
- group: operate
  title: ''
  type: ChangeLog
  url: https://app.userose.ai/documentation/changelog
- group: company
  title: ''
  type: Blog
  url: https://userose.ai/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://userose.ai/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.userose.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://userose.ai/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://userose.ai/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://userose.ai/contact/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/inboundx
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/userose
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://userose.ai/privacy-policy/
- group: other
  title: ''
  type: AITransparency
  url: https://app.userose.ai/documentation/changelog
created: '2026-12-24'
description: 'Rose (Rose Software Inc., San Francisco) builds an AI business agent for B2B inbound marketing: one agent on a company''s website and in AI apps such as ChatGPT and Claude that answers buyers'' questions, qualifies them on the ICP, identifies accounts and books meetings. For AI agents it runs Ask Rose, a keyless HTTP, MCP, A2A and NLWeb surface at ask.userose.ai that lets assistants question any participating company''s official website agent, plus webhooks, a browser widget API and an open-source vendor SDK for Rose for Agents.'
image: https://userose.ai/favicon.ico
jsonld:
- class_count: 1
  name: Userose Ai Context
  property_count: 7
  slug: userose-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at ask.userose.ai over streamable HTTP; 7 tools listed.
  name: Rose MCP Server
  slug: ai-userose-website-agent
modified: '2026-12-24'
name: Rose
nav: Providers
network: true
overview: 'Rose publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Ask API, and 2 more. Tagged areas include Company, Artificial Intelligence, AI Agents, Marketing, and Sales.


  The Rose catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Rose''s developer surface includes changelog, authentication, documentation, engineering blog, pricing, support, and 31 more developer resources.'
plans:
- name: Rose Plans Pricing
  plan_count: 2
  slug: userose-ai-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 3
  name: Rose Rate Limits
  slug: userose-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Rose API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: userose-ai-rules
score:
  band: developing
  composite: 51.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 17.9
      score: 26.4
      weight: 0.15
    base: 50.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.77
  coverage:
    artifact_dirs: 27
    catalog_earned: 67.8
    catalog_earned_first_party: 20.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 61.1
    developer_ergonomics: 36.6
    discoverability: 75.0
    operational_transparency: 54.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 26.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Rose Authentication
  slug: userose-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Rose Domain Security
  slug: userose-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: ask-website-agent
  slug: userose-ai-ask-website-agent
  url: https://artifacts.apis.io/userose-ai/skills/userose-ai-ask-website-agent.md
slug: userose-ai
tags:
- Company
- Artificial Intelligence
- AI Agents
- Marketing
- Sales
- Lead Qualification
- Conversational AI
- MCP
- B2B
website: https://userose.ai/
---
