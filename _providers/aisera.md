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
  band: agent-aware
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
    error_semantics: documented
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
  score: 22.2
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: Push data directly into the Aisera platform from any external system that supports webhooks — Knowledge Articles and Requests. Authenticates with an x-app-token header plus an OAuth 2.0 password-grant
  name: Aisera Ingestion APIs
  slug: aisera-ingestion-apis
- description: GET /dsexecution returns ingestion-pipeline job status (SUCCEEDED / PENDING / RUNNING / FAILED / KILLED) and run metrics for a tenant's data source. Uses HTTP Basic auth.
  name: Aisera Data Source Ingestion Monitoring API
  slug: aisera-data-source-ingestion-monitoring-api
- description: SCIM-style user lifecycle endpoints — /scim/provision-user, /scim/update-user and /scim/de-provision-user — for managing Aisera platform users. Basic or Bearer auth plus x-app-token.
  name: Aisera User Provisioning APIs
  slug: aisera-user-provisioning-apis
- description: Build custom conversational interfaces for AiseraGPT applications — decoration, NLP/NLU processing, slot filling, context management, and notifications — over REST and WebSocket.
  name: Aisera Conversation & Workflows API and WebSocket
  slug: aisera-conversation-workflows-api-and-websocket
artifact_total: 9
asyncapis:
- description: ''
  name: Aisera Events Webhooks
  slug: aisera-events-webhooks
common:
- group: other
  title: Automation Anywhere
  type: ParentCompany
  url: https://apis.io/providers/automation-anywhere/
- group: company
  title: ''
  type: Website
  url: https://aisera.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.aisera.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aisera.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.aisera.com/apis/apis.md
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aisera.com/overview-of-aisera/getting-started-guide.md
- group: company
  title: ''
  type: Blog
  url: https://aisera.com/blog/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.aisera.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.aisera.com/product-release-notes
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.aisera.com/aisera-platform/llm-operations/understanding-llm-capabilities/llm-lifecycle/bot-deprecation/bot-deprecation-guidelines.md
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aisera.com/privacy-policy/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.aisera.com/
- group: auth
  title: ''
  type: Compliance
  url: https://www.automationanywhere.com/products/security
- group: auth
  title: ''
  type: Security
  url: https://www.automationanywhere.com/legal/vulnerability-disclosure-policy
- group: agent
  href: https://artifacts.apis.io/aisera/llms/aisera-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aisera-llms.txt
- group: auth
  href: https://artifacts.apis.io/aisera/authentication/aisera-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aisera-authentication.yml
- group: design
  href: https://artifacts.apis.io/aisera/conventions/aisera-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aisera-conventions.yml
- group: design
  href: https://artifacts.apis.io/aisera/errors/aisera-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aisera-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aisera/lifecycle/aisera-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aisera-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/aisera/changelog/aisera-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/aisera-changelog.yml
- group: design
  href: https://artifacts.apis.io/aisera/conformance/aisera-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aisera-conformance.yml
- group: auth
  href: https://artifacts.apis.io/aisera/security/aisera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aisera-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/aisera/security/aisera-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aisera-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aisera/security/aisera-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/aisera-trust-center.yml
- group: design
  href: https://artifacts.apis.io/aisera/components/aisera-components.yml
  title: ''
  type: Components
  url: components/aisera-components.yml
- group: design
  href: https://artifacts.apis.io/aisera/data-model/aisera-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aisera-data-model.yml
- group: design
  href: https://artifacts.apis.io/aisera/asyncapi/aisera-events-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/aisera-events-webhooks.yml
created: '2026-07-17'
description: Aisera is an enterprise agentic AI platform that builds, deploys, and orchestrates AI agents and assistants for IT service management, HR, finance, procurement, and customer service. The AiseraGPT platform combines domain-specific LLMs, conversational AI, enterprise/neural search, knowledge generation, and AI workflow automation to autonomously resolve requests, deflect tickets, and serve knowledge across channels (Webchat, Slack, MS Teams, email, IVR, and more). For developers, Aisera exposes tenant-scoped REST APIs — Ingestion APIs for pushing knowledge and requests into the platform, a Data Source Ingestion Monitoring API, SCIM-style User Provisioning APIs, and a Conversation & Workflows API with WebSocket — plus Event Studio for event-driven workflows and a large library of data-source connectors. Aisera was acquired by Automation Anywhere.
image: https://aisera.com/wp-content/uploads/2025/06/homepage-social-card.png
layout: provider
modified: '2026-07-17'
name: Aisera
nav: Providers
network: true
overview: 'Aisera is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Conversational AI, ITSM, and Customer Service.


  The Aisera catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Aisera''s developer surface includes documentation, API reference, getting-started guide, engineering blog, changelog, authentication, and 21 more developer resources.'
random_paper: 29
score:
  band: thin
  composite: 33.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.4
      facet: regulatory
      mean: 17.9
      score: 27.2
      weight: 0.15
    base: 32.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.82
  coverage:
    artifact_dirs: 17
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 30.2
    discoverability: 78.6
    operational_transparency: 31.0
  previous_composite: 33.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hitrust
    jurisdictions_satisfied: 2
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aisera/aisera-2026-07-25T195449.png
security:
- kind: authentication
  name: Aisera Authentication
  slug: aisera-authentication
  summary_line: oauth2/http/apiKey · 4 schemes
- kind: domain-security
  name: Aisera Domain Security
  slug: aisera-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Aisera Vulnerability Disclosure
  slug: aisera-vulnerability-disclosure
  summary_line: security.txt
- kind: trust-center
  name: Aisera Trust Center
  slug: aisera-trust-center
  summary_line: SOC 1 Type 2, SOC 2 Type 2, ISO 27001, ISO 22301, HITRUST, GDPR, FIPS-140
slug: aisera
tags:
- Company
- AI Agents
- Conversational AI
- ITSM
- Customer Service
- Enterprise Search
- AI Copilot
- Knowledge Management
- Workflow Automation
- LLM
website: https://aisera.com
---
