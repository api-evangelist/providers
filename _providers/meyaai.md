---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    mcp_server: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Meya Grid HTTP gateway that receives inbound integration and API/webhook events for a Meya app. Webhook URLs follow the format https://grid.meya.ai/gateway/v2/{integration}/{app_id}/{dot_path}.
  name: Meya Grid Gateway
  slug: meya-grid-gateway
artifact_total: 3
asyncapis:
- description: ''
  name: Meyaai Webhooks
  slug: meyaai-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://meya.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.meya.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.meya.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.meya.ai/reference
- group: company
  title: ''
  type: Blog
  url: https://www.meya.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/meya-customers
- group: start
  title: ''
  type: SignUp
  url: https://www.meya.ai/article/sign-up
- group: operate
  title: ''
  type: StatusPage
  url: https://meya-v2.statuspage.io/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.meya.ai/docs/changelog
- group: agent
  href: https://artifacts.apis.io/meyaai/llms/meyaai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/meyaai-llms.txt
- group: build
  href: https://artifacts.apis.io/meyaai/packages/meyaai-packages.yml
  title: ''
  type: Packages
  url: packages/meyaai-packages.yml
- group: build
  href: https://artifacts.apis.io/meyaai/packages/meyaai-packages.yml
  title: ''
  type: SDKs
  url: packages/meyaai-packages.yml
- group: build
  href: https://artifacts.apis.io/meyaai/cli/meyaai-cli.yml
  title: ''
  type: CLI
  url: cli/meyaai-cli.yml
- group: design
  href: https://artifacts.apis.io/meyaai/components/meyaai-components.yml
  title: ''
  type: Components
  url: components/meyaai-components.yml
- group: design
  href: https://artifacts.apis.io/meyaai/asyncapi/meyaai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/meyaai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/meyaai/lifecycle/meyaai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/meyaai-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/meyaai/security/meyaai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meyaai-domain-security.yml
created: '2026-07-17'
description: Meya is a chatbot and CX-automation platform for building, coding, and launching customer-support conversational apps, digital assistants, and workflow automation. Developers use the Grid platform and Console to script flows in BFML (a YAML syntax with Jinja2 templating) and Python 3 with async I/O, embed the Meya Orb chat UI on web and mobile, and connect messaging, support, NLU, and analytics integrations (WhatsApp, Facebook Messenger, Twilio, Zendesk, Front, Salesforce, Dialogflow, Wit.ai, Segment). The platform exposes an HTTP gateway for inbound integration/API webhooks, a first-party Meya CLI for local development with live push, and the Orb SDKs for web, Flutter, and iOS.
image: https://files.readme.io/0187488-small-meya-wordmark.png
layout: provider
modified: '2026-07-20'
name: Meya.ai
nav: Providers
network: true
overview: 'Meya.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Chatbots, Conversational AI, Customer Service, and CX Automation.


  The Meya.ai catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Meya.ai''s developer surface includes documentation, API reference, engineering blog, signup flow, changelog, CLI, and 11 more developer resources.'
random_paper: 30
score:
  band: thin
  composite: 28.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.36
      facet: regulatory
      mean: 17.9
      score: 2.2
      weight: 0.15
    base: 30.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.14
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 34.9
    discoverability: 73.2
    operational_transparency: 33.3
  previous_composite: 28.1
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/meyaai/meyaai-2026-08-07T172812.png
security:
- kind: domain-security
  name: Meya.ai Domain Security
  slug: meyaai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: meyaai
tags:
- Company
- Chatbots
- Conversational AI
- Customer Service
- CX Automation
- Messaging
- Webhook
- Developer Platform
website: https://meya.ai
---
