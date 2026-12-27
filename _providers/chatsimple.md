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
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 30.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The only publicly documented HTTP endpoints Chatsimple (now Expertise AI) publishes. Documented on the Zapier integration page of docs.expertise.ai as four operations under the base URL https://api.ex
  name: Expertise AI Zapier / Leads API
  slug: chatsimple-zapier-leads-api
- description: 'A remote Model Context Protocol server at https://api.expertise.ai/mcp, found by direct probe of the API host root and documented nowhere on the provider''s site. It implements the MCP Streamable HTTP '
  name: Expertise AI MCP Server
  slug: chatsimple-mcp-server
artifact_total: 10
asyncapis:
- description: ''
  name: Chatsimple Webhooks
  slug: chatsimple-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://www.expertise.ai
- group: start
  title: ''
  type: Portal
  url: https://my.expertise.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.expertise.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.expertise.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.expertise.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://my.expertise.ai?signup=true
- group: start
  title: ''
  type: Login
  url: https://my.expertise.ai/?log_in=true
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.expertise.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.expertise.ai/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.expertise.ai/contact-us
- group: auth
  href: https://artifacts.apis.io/chatsimple/security/chatsimple-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/chatsimple-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.expertise.ai/
- group: commercial
  href: https://artifacts.apis.io/chatsimple/plans/chatsimple-plans.yml
  title: ''
  type: Plans
  url: plans/chatsimple-plans.yml
- group: auth
  href: https://artifacts.apis.io/chatsimple/security/chatsimple-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chatsimple-domain-security.yml
- group: docs
  title: ''
  type: APIReference
  url: https://docs.expertise.ai/live/integrations/zapier
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.expertise.ai/getting-started/connect
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ChatSimple
- group: operate
  title: ''
  type: Roadmap
  url: https://www.expertise.ai/roadmap
- group: operate
  href: https://artifacts.apis.io/chatsimple/changelog/chatsimple-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/chatsimple-changelog.yml
- group: agent
  href: https://artifacts.apis.io/chatsimple/mcp/chatsimple-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/chatsimple-mcp.yml
- group: auth
  href: https://artifacts.apis.io/chatsimple/authentication/chatsimple-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chatsimple-authentication.yml
- group: design
  href: https://artifacts.apis.io/chatsimple/conventions/chatsimple-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chatsimple-conventions.yml
- group: design
  href: https://artifacts.apis.io/chatsimple/asyncapi/chatsimple-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/chatsimple-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/chatsimple/rate-limits/chatsimple-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chatsimple-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/chatsimple/lifecycle/chatsimple-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/chatsimple-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/chatsimple/conformance/chatsimple-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chatsimple-conformance.yml
- group: build
  href: https://artifacts.apis.io/chatsimple/packages/chatsimple-packages.yml
  title: ''
  type: Packages
  url: packages/chatsimple-packages.yml
- group: design
  href: https://artifacts.apis.io/chatsimple/components/chatsimple-components.yml
  title: ''
  type: Components
  url: components/chatsimple-components.yml
- group: agent
  href: https://artifacts.apis.io/chatsimple/llms/chatsimple-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chatsimple-llms.txt
- group: commercial
  href: https://artifacts.apis.io/chatsimple/terms/chatsimple-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chatsimple-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chatsimple/privacy/chatsimple-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chatsimple-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chatsimple/eligibility/chatsimple-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chatsimple-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/chatsimple/ai-preferences/chatsimple-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/chatsimple-ai-preferences.yml
created: '2026-07-17'
description: Chatsimple (now operating as Expertise AI, expertise.ai) is an AI agent platform for revenue and go-to-market teams. It builds no-code conversational AI sales agents and chatbots that engage website visitors, qualify and capture leads, book meetings, and answer questions from a trained knowledge base, plus a Voice AI assistant and an "Expertise Assistant" library of 100+ pre-built GTM plays that automate prospecting, pipeline management, and outreach. The platform embeds on any website, integrates with CRM and communication tools such as HubSpot, Salesforce, Slack, Zapier, Marketo, and LeanData, and offers API access on its Enterprise tier. It is SOC 2 Type II, SOC 3, GDPR, and CCPA aligned with a public trust center. Originally launched as chatsimple.ai, the company rebranded to Expertise AI; chatsimple.ai now redirects to expertise.ai.
finops:
- has_sources: true
  method: derived
  name: Chatsimple Finops
  primary_unit: user
  service_category: ''
  slug: chatsimple-finops
  template: false
image: https://www.expertise.ai/images/og-home-page.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.expertise.ai over HTTP requiring an API key.
  name: Chatsimple MCP Server
  slug: expertise-ai
modified: '2026-08-13'
name: Chatsimple
nav: Providers
network: true
overview: 'Chatsimple is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Conversational AI, Chatbots, and Lead Generation.


  The Chatsimple catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Chatsimple''s developer surface includes developer portal, documentation, engineering blog, pricing, signup flow, support, API reference, and 26 more developer resources.'
plans:
- name: Chatsimple Plans
  plan_count: 9
  slug: chatsimple-plans
random_paper: 26
rate_limits:
- limit_count: 0
  name: Chatsimple Rate Limits
  slug: chatsimple-rate-limits
score:
  band: developing
  composite: 52.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.32
      facet: regulatory
      mean: 17.9
      score: 26.7
      weight: 0.15
    base: 51.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.54
  coverage:
    artifact_dirs: 26
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 55.8
    discoverability: 75.0
    operational_transparency: 31.0
  previous_composite: 52.5
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chatsimple/chatsimple-2026-07-25T205118.png
security:
- kind: authentication
  name: Chatsimple Authentication
  slug: chatsimple-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Chatsimple Domain Security
  slug: chatsimple-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Chatsimple Trust Center
  slug: chatsimple-trust-center
  summary_line: SOC 2 Type 1, SOC 2 Type 2, SOC 3, GDPR, CCPA
slug: chatsimple
tags:
- Company
- AI Agents
- Conversational AI
- Chatbots
- Lead Generation
- Sales Automation
- CRM Integration
- Voice AI
- Go-To-Market
- Customer Engagement
website: https://www.expertise.ai
---
