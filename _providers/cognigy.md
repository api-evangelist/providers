---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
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
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Cognigy.AI REST API for managing AI Agents throughout their lifecycle — deployment and snapshots, flow configuration and interaction, endpoints, resource monitoring, administration and user manage
  name: Cognigy.AI API
  slug: cognigyai-api
artifact_total: 6
asyncapis:
- description: ''
  name: Cognigy Webhooks
  slug: cognigy-webhooks
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.cognigy.com/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/cognigy/security/cognigy-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cognigy-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cognigy/security/cognigy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cognigy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cognigy.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.cognigy.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cognigy.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.cognigy.com/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cognigy.com/ai/for-developers/developers/api-and-cli/
- group: operate
  title: ''
  type: Support
  url: https://support.cognigy.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.cognigy.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Cognigy
- group: start
  title: ''
  type: SignUp
  url: https://www.cognigy.com/get-demo
- group: start
  title: ''
  type: Login
  url: https://app.cognigy.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cognigy.com/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.cognigy.com/release-notes/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.cognigy.com/
- group: build
  href: https://artifacts.apis.io/cognigy/packages/cognigy-packages.yml
  title: ''
  type: Packages
  url: packages/cognigy-packages.yml
- group: build
  href: https://artifacts.apis.io/cognigy/packages/cognigy-packages.yml
  title: ''
  type: SDKs
  url: packages/cognigy-packages.yml
- group: build
  href: https://artifacts.apis.io/cognigy/cli/cognigy-cli.yml
  title: ''
  type: CLI
  url: cli/cognigy-cli.yml
- group: design
  href: https://artifacts.apis.io/cognigy/components/cognigy-components.yml
  title: ''
  type: Components
  url: components/cognigy-components.yml
- group: auth
  href: https://artifacts.apis.io/cognigy/authentication/cognigy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cognigy-authentication.yml
- group: design
  href: https://artifacts.apis.io/cognigy/conventions/cognigy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cognigy-conventions.yml
- group: design
  href: https://artifacts.apis.io/cognigy/asyncapi/cognigy-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cognigy-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/cognigy/changelog/cognigy-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cognigy-changelog.yml
- group: agent
  href: https://artifacts.apis.io/cognigy/llms/cognigy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cognigy-llms.txt
- group: start
  href: https://artifacts.apis.io/cognigy/sandbox/cognigy-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cognigy-sandbox.yml
- group: other
  href: https://artifacts.apis.io/cognigy/privacy/cognigy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cognigy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cognigy/compliance/cognigy-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cognigy-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cognigy/Extensions
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cognigy/cognigy-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cognigy/Webchat
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cognigy/cognigy-mcp
created: '2026-07-17'
description: Cognigy (now NiCE Cognigy, following NICE's 2024 acquisition) is an enterprise conversational and agentic AI platform for building, deploying, and operating AI Agents across voice, chat, and messaging channels. Cognigy.AI lets teams design conversational flows, connect large language models and knowledge bases, orchestrate omnichannel customer service automation, and augment human contact center agents with real-time Agent Copilot assistance. The platform exposes a comprehensive REST API (the Cognigy.AI API) for managing agents, snapshots, flows, endpoints, users, and organizations, an OData analytics endpoint, webhook and REST endpoints for real-time interactions, a Socket client for webchat, an embeddable Webchat widget, and a first-party command-line interface for managing local copies of virtual agent projects.
image: https://www.cognigy.com/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at docs.cognigy.com over HTTP; 3 tools listed.
  name: Cognigy MCP Server
  slug: cognigy
modified: '2026-10-06'
name: Cognigy
nav: Providers
network: true
overview: 'Cognigy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Conversational AI, AI Agents, Contact Center, and Customer Service Automation.


  The Cognigy catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Cognigy''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, changelog, and 25 more developer resources.'
random_paper: 32
score:
  band: thin
  composite: 38.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.06
      facet: regulatory
      mean: 17.9
      score: 18.3
      weight: 0.15
    base: 38.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.74
  coverage:
    artifact_dirs: 24
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 48.1
    discoverability: 75.0
    operational_transparency: 11.9
  previous_composite: 38.7
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 18.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cognigy/cognigy-2026-07-25T210022.png
security:
- kind: authentication
  name: Cognigy Authentication
  slug: cognigy-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Cognigy Domain Security
  slug: cognigy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Cognigy Trust Center
  slug: cognigy-trust-center
  summary_line: SOC 2, ISO 27001
slug: cognigy
tags:
- Company
- Conversational AI
- AI Agents
- Contact Center
- Customer Service Automation
- Chatbots
- Voice AI
- Virtual Agents
- Enterprise AI
- Omnichannel
website: https://www.cognigy.com/
---
