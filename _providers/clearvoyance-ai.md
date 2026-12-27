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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 49.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Clearvoyance Agentic Access
  operation_count: 18
  slug: clearvoyance-ai-agentic-access
  summary_line: 18 operations · 10 acting
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server exposing the agent API operations as tools (get_pricing, create_account, quote_campaign, launch_campaign, get_campaign_results, analyze_campaign and more) plus legacy
  name: Clearvoyance MCP Server
  slug: clearvoyance-mcp-server
- description: 'Remote MCP connector for people using an AI assistant (Claude, ChatGPT, Gemini and others): OAuth 2.1 sign-in with PKCE and dynamic client registration, scope campaigns; plan a survey in the chat and '
  name: Clearvoyance Assistant Connector (MCP)
  slug: clearvoyance-assistant-connector
- baseURL: https://clearvoyance.ai/api/v1
  baseurl_source: declared
  description: The Account API from Clearvoyance, for account.
  name: Clearvoyance Account API
  slug: clearvoyance-ai-account-api
- baseURL: https://clearvoyance.ai/api/v1
  baseurl_source: declared
  description: The Accounts API from Clearvoyance, for accounts.
  name: Clearvoyance Accounts API
  slug: clearvoyance-ai-accounts-api
- baseURL: https://clearvoyance.ai/api/v1
  baseurl_source: declared
  description: The Campaigns API from Clearvoyance, for campaigns.
  name: Clearvoyance Campaigns API
  slug: clearvoyance-ai-campaigns-api
- baseURL: https://clearvoyance.ai/api/v1
  baseurl_source: declared
  description: The Pricing API from Clearvoyance, for pricing.
  name: Clearvoyance Pricing API
  slug: clearvoyance-ai-pricing-api
- baseURL: https://clearvoyance.ai/api/v1
  baseurl_source: declared
  description: The Surveys API from Clearvoyance, for surveys.
  name: Clearvoyance Surveys API
  slug: clearvoyance-ai-surveys-api
- baseURL: https://clearvoyance.ai/api/v1
  baseurl_source: declared
  description: The Top Ups API from Clearvoyance, for top ups.
  name: Clearvoyance Top Ups API
  slug: clearvoyance-ai-top-ups-api
artifact_total: 20
common:
- group: build
  href: https://artifacts.apis.io/clearvoyance-ai/integrations/clearvoyance-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/clearvoyance-ai-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/clearvoyance-ai/agentic-access/clearvoyance-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/clearvoyance-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/clearvoyance-ai/rate-limits/clearvoyance-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/clearvoyance-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/clearvoyance-ai/plans/clearvoyance-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clearvoyance-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/clearvoyance-ai/rules/clearvoyance-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/clearvoyance-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/clearvoyance-ai/json-ld/clearvoyance-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/clearvoyance-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/clearvoyance-ai/vocabulary/clearvoyance-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/clearvoyance-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/clearvoyance-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/clearvoyance-ai/data-model/clearvoyance-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clearvoyance-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/clearvoyance-ai/conventions/clearvoyance-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/clearvoyance-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/clearvoyance-ai/conventions/clearvoyance-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clearvoyance-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/clearvoyance-ai/sandbox/clearvoyance-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/clearvoyance-ai-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/clearvoyance-ai/lifecycle/clearvoyance-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/clearvoyance-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/clearvoyance-ai/lifecycle/clearvoyance-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/clearvoyance-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/clearvoyance-ai/errors/clearvoyance-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/clearvoyance-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/clearvoyance-ai/errors/clearvoyance-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/clearvoyance-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/clearvoyance-ai/conformance/clearvoyance-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clearvoyance-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/clearvoyance-ai/llms/clearvoyance-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clearvoyance-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/clearvoyance-ai/mcp/clearvoyance-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/clearvoyance-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/clearvoyance-ai/mcp/clearvoyance-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/clearvoyance-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/clearvoyance-ai/well-known/clearvoyance-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clearvoyance-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/clearvoyance-ai/hosts/clearvoyance-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/clearvoyance-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/clearvoyance-ai/vendors/clearvoyance-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/clearvoyance-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/clearvoyance-ai/authentication/clearvoyance-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clearvoyance-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/clearvoyance-ai/security/clearvoyance-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clearvoyance-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clearvoyance.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://clearvoyance.ai/aeo
- group: start
  title: ''
  type: GettingStarted
  url: https://clearvoyance.ai/how-it-works
- group: commercial
  title: ''
  type: Pricing
  url: https://clearvoyance.ai/pricing
- group: operate
  title: ''
  type: Support
  url: https://clearvoyance.ai/faq
- group: operate
  title: ''
  type: Contact
  url: https://clearvoyance.ai/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clearvoyance.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clearvoyance.ai/privacy
- group: other
  title: ''
  type: X
  url: https://x.com/clearvoyanceAI
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://clearvoyance.ai/privacy
created: '2026-12-24'
description: 'Clearvoyance runs customer feedback surveys for small businesses: one 0 to 10 question placed in the emails, receipts or website a business already has, answered by real people by voice or text, anonymously or named, with every answer plus an AI report that says what to fix. It publishes an agent API for software with no person behind it: a JSON API at clearvoyance.ai/api/v1 described by a public OpenAPI 3.1 document, and the same operations as a remote MCP server at clearvoyance.ai/mcp, using an API key and a prepaid balance with a free sandbox mode that moves no money. People in an AI assistant use a separate OAuth-protected MCP connector at clearvoyance.ai/connect/mcp. Campaigns are priced flat by size and charged at launch; website users buy answer packs that never expire.'
image: https://clearvoyance.ai/og-image.png
json_schemas:
- name: Ok
  property_count: 1
  slug: clearvoyance-ai-ok
jsonld:
- class_count: 2
  name: Clearvoyance Ai Context
  property_count: 4
  slug: clearvoyance-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at clearvoyance.ai; 28 tools listed.
  name: Clearvoyance MCP servers
  slug: clearvoyance-mcp-servers
modified: '2026-12-24'
name: Clearvoyance
nav: Providers
network: true
overview: 'Clearvoyance publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Accounts API, Campaigns API, and 5 more. Tagged areas include Company, Customer Feedback, Surveys, NPS, and Artificial Intelligence.


  The Clearvoyance catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Clearvoyance''s developer surface includes sandbox, authentication, documentation, getting-started guide, pricing, support, and 29 more developer resources.'
plans:
- name: Clearvoyance Plans Pricing
  plan_count: 23
  slug: clearvoyance-ai-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 1
  name: Clearvoyance Rate Limits
  slug: clearvoyance-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Clearvoyance API Rules
  rule_count: 52
  severity_counts:
    error: 48
    hint: 0
    info: 3
    warn: 1
  slug: clearvoyance-ai-rules
score:
  band: developing
  composite: 49.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.16
  coverage:
    artifact_dirs: 25
    catalog_earned: 73.2
    catalog_earned_first_party: 20.0
    catalog_gap: 41.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 63.6
    developer_ergonomics: 45.9
    discoverability: 75.0
    operational_transparency: 26.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Clearvoyance Authentication
  slug: clearvoyance-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Clearvoyance Domain Security
  slug: clearvoyance-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: clearvoyance-ai-sandbox-post-purchase-feedback
  slug: clearvoyance-ai-sandbox-post-purchase-feedback
  url: https://artifacts.apis.io/clearvoyance-ai/skills/clearvoyance-ai-sandbox-post-purchase-feedback.md
- name: clearvoyance-ai-targeted-invitations
  slug: clearvoyance-ai-targeted-invitations
  url: https://artifacts.apis.io/clearvoyance-ai/skills/clearvoyance-ai-targeted-invitations.md
- name: clearvoyance-ai-top-up-and-close-account
  slug: clearvoyance-ai-top-up-and-close-account
  url: https://artifacts.apis.io/clearvoyance-ai/skills/clearvoyance-ai-top-up-and-close-account.md
slug: clearvoyance-ai
tags:
- Company
- Customer Feedback
- Surveys
- NPS
- Artificial Intelligence
- MCP
- Agents
- Voice
website: https://clearvoyance.ai/
---
