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
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: false
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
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
  score: 30.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Build, run and observe PolyAI voice and chat agents from your own systems. Three REST API families (Agents, Conversations, Webhooks & Alerts) plus Chat, SMS, Outbound Calling, Handoff, DNI, External E
  name: PolyAI Platform API
  slug: polyai-platform-api
artifact_total: 5
asyncapis:
- description: ''
  name: Polyai Webhooks
  slug: polyai-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://www.polyai.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.poly.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.poly.ai/api-reference/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.poly.ai/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.poly.ai/api-reference/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PolyAI-LDN
- group: auth
  title: ''
  type: Compliance
  url: https://docs.poly.ai/legal/compliance
- group: agent
  href: https://artifacts.apis.io/polyai/llms/polyai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/polyai-llms.txt
- group: design
  href: https://artifacts.apis.io/polyai/errors/polyai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/polyai-error-codes.yml
- group: auth
  href: https://artifacts.apis.io/polyai/authentication/polyai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/polyai-authentication.yml
- group: design
  href: https://artifacts.apis.io/polyai/conventions/polyai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/polyai-conventions.yml
- group: design
  href: https://artifacts.apis.io/polyai/lifecycle/polyai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/polyai-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/polyai/lifecycle/polyai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/polyai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/polyai/asyncapi/polyai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/polyai-webhooks.yml
- group: build
  href: https://artifacts.apis.io/polyai/packages/polyai-packages.yml
  title: ''
  type: Packages
  url: packages/polyai-packages.yml
- group: build
  href: https://artifacts.apis.io/polyai/cli/polyai-cli.yml
  title: ''
  type: CLI
  url: cli/polyai-cli.yml
- group: design
  href: https://artifacts.apis.io/polyai/conformance/polyai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/polyai-conformance.yml
- group: auth
  href: https://artifacts.apis.io/polyai/security/polyai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/polyai-domain-security.yml
- group: other
  href: https://artifacts.apis.io/polyai/compliance/polyai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/polyai-compliance.yml
created: '2026-07-17'
description: PolyAI builds enterprise-grade voice and chat AI agents that handle real customer service conversations across 24+ languages, with 99.994% production uptime. The PolyAI Platform exposes three REST API families — an Agents API to create, branch, configure and deploy agents through environments; a Conversations API to retrieve transcripts, audio, metrics and session data; and a Webhooks & Alerts surface for real-time event notifications — plus Chat, SMS, Outbound Calling, Handoff, DNI, External Events, Messaging (WebSocket) and a WebRTC Gateway. Authentication is header-based (x-api-key) with region-scoped keys, and a Python Agent Development Kit (ADK) offers a Git-like local build-pull-push workflow. Backed by Khosla Ventures and profiled in the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/polyai.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.us.poly.ai over HTTP; 129 tools listed.
  name: Polyai MCP Server
  slug: polyai
modified: '2026-07-20'
name: Polyai
nav: Providers
network: true
overview: 'Polyai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Conversational AI, Voice AI, Customer Service, and Contact Center.


  The Polyai catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Polyai''s developer surface includes documentation, API reference, getting-started guide, authentication, CLI, and 14 more developer resources.'
random_paper: 14
score:
  band: thin
  composite: 35.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.13
      facet: regulatory
      mean: 17.9
      score: 17.0
      weight: 0.15
    base: 35.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.51
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 58.1
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 35.5
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/polyai/polyai-2026-09-02T151704.png
security:
- kind: authentication
  name: Polyai Authentication
  slug: polyai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Polyai Domain Security
  slug: polyai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: polyai
tags:
- Company
- Conversational AI
- Voice AI
- Customer Service
- Contact Center
- Agents
- Speech Recognition
- Text-to-Speech
- Webhook
- Enterprise
website: https://www.polyai.com/
---
