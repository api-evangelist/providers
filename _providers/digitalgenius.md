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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: HTTP API and flow-execution surface for DigitalGenius AI agents, including generic DG API calls, flow execution, JSON handling, and the hosted MCP server. Region-scoped EU/US hosts, HTTP Basic (encode
  name: DigitalGenius API
  slug: digitalgenius-api
artifact_total: 6
asyncapis:
- description: ''
  name: Digitalgenius Webhooks
  slug: digitalgenius-webhooks
common:
- group: company
  title: ''
  type: Blog
  url: https://www.digitalgenius.com/resources/blog
- group: company
  title: ''
  type: Website
  url: http://www.digitalgenius.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.digitalgenius.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.digitalgenius.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.digitalgenius.com/docs/generic-digitalgenius-api-call
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.digitalgenius.com/docs/create-basic-token
- group: operate
  title: ''
  type: Support
  url: https://docs.digitalgenius.com/docs/create-a-ticket-on-support-portal.md
- group: operate
  title: ''
  type: StatusPage
  url: https://status.digitalgenius.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.digitalgenius.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.digitalgenius.com/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://www.digitalgenius.com/sign-in
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DigitalGenius
- group: agent
  href: https://artifacts.apis.io/digitalgenius/mcp/digitalgenius-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/digitalgenius-mcp.yml
- group: agent
  href: https://artifacts.apis.io/digitalgenius/llms/digitalgenius-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/digitalgenius-llms.txt
- group: auth
  href: https://artifacts.apis.io/digitalgenius/authentication/digitalgenius-authentication.yml
  title: ''
  type: Authentication
  url: authentication/digitalgenius-authentication.yml
- group: build
  href: https://artifacts.apis.io/digitalgenius/packages/digitalgenius-packages.yml
  title: ''
  type: Packages
  url: packages/digitalgenius-packages.yml
- group: build
  href: https://artifacts.apis.io/digitalgenius/packages/digitalgenius-packages.yml
  title: ''
  type: SDKs
  url: packages/digitalgenius-packages.yml
- group: design
  href: https://artifacts.apis.io/digitalgenius/components/digitalgenius-components.yml
  title: ''
  type: Components
  url: components/digitalgenius-components.yml
- group: design
  href: https://artifacts.apis.io/digitalgenius/conventions/digitalgenius-conventions.yml
  title: ''
  type: Conventions
  url: conventions/digitalgenius-conventions.yml
- group: design
  href: https://artifacts.apis.io/digitalgenius/asyncapi/digitalgenius-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/digitalgenius-webhooks.yml
- group: design
  href: https://artifacts.apis.io/digitalgenius/lifecycle/digitalgenius-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/digitalgenius-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/digitalgenius/security/digitalgenius-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/digitalgenius-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/digitalgenius/security/digitalgenius-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/digitalgenius-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/digitalgenius/terms/digitalgenius-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/digitalgenius-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/digitalgenius/privacy/digitalgenius-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/digitalgenius-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/digitalgenius/compliance/digitalgenius-compliance.yml
  title: ''
  type: Attestations
  url: compliance/digitalgenius-compliance.yml
- group: other
  href: https://artifacts.apis.io/digitalgenius/eligibility/digitalgenius-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/digitalgenius-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/digitalgenius/ai-preferences/digitalgenius-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/digitalgenius-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/digitalgenius/data-license/digitalgenius-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/digitalgenius-data-license.yml
created: '2026-07-17'
description: DigitalGenius is an AI agent platform purpose-built for ecommerce and retail customer service. It automates pre- and post-purchase support, fully resolving customer issues such as order tracking, returns and exchanges, subscription management, and warranty claims by orchestrating "flows" that deeply integrate with a brand's existing systems (helpdesks like Zendesk, Freshchat, Freshdesk, Kustomer, Gorgias and Salesforce Service Cloud, plus dozens of carriers, WMS/OMS and logistics providers). Developers connect via a documented HTTP API, an embeddable Genius Chat headless SDK (web, iOS, Android, Expo), and an official hosted Model Context Protocol (MCP) server, with region-scoped EU and US hosts and Auth0-backed platform authentication.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/digitalgenius.png
layout: provider
mcp_servers:
- description: Remote MCP server at flow-server.eu.dgdeepai.com over HTTP.
  name: DigitalGenius MCP Server
  slug: digitalgenius
modified: '2026-10-06'
name: DigitalGenius
nav: Providers
network: true
overview: 'DigitalGenius is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Customer Service, E-Commerce, Artificial Intelligence, and AI Agents.


  The DigitalGenius catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  DigitalGenius'' developer surface includes engineering blog, documentation, API reference, getting-started guide, support, signup flow, authentication, and 22 more developer resources.'
random_paper: 25
score:
  band: developing
  composite: 40.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 17.9
      score: 19.5
      weight: 0.15
    base: 40.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.6
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 45.3
    discoverability: 75.0
    operational_transparency: 26.2
  previous_composite: 40.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/digitalgenius/digitalgenius-2026-07-25T212022.png
security:
- kind: authentication
  name: DigitalGenius Authentication
  slug: digitalgenius-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: DigitalGenius Domain Security
  slug: digitalgenius-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: DigitalGenius Trust Center
  slug: digitalgenius-trust-center
  summary_line: trust center published
slug: digitalgenius
tags:
- Company
- Customer Service
- E-Commerce
- Artificial Intelligence
- AI Agents
- Conversational AI
- Customer Support Automation
- Retail
- MCP
website: http://www.digitalgenius.com/
---
