---
access_model:
  confidence: medium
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Real-time WebSocket session API used by the Web SDK to connect a browser client to a Digital Person running on the Soul Machines session server. A session is authenticated with either an API key (conf
  name: Soul Machines Digital Person Session
  slug: soul-machines-digital-person-session
- description: REST/callback contract for building web services ("skills") that respond to a Digital Person's conversational user input — NLP-adapter skills, intent matching, and pre/post processing stages. Skills a
  name: Soul Machines Skills API
  slug: soul-machines-skills-api
artifact_total: 9
asyncapis:
- description: ''
  name: Soul Machines Skills Webhooks
  slug: soul-machines-skills-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/soul-machines/plans/soul-machines-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/soul-machines-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/soul-machines/security/soul-machines-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/soul-machines-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.soulmachines.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.soulmachines.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.soulmachines.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.soulmachines.com/web-sdk/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.soulmachines.com/web-sdk/
- group: operate
  title: ''
  type: Support
  url: https://support.soulmachines.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/soulmachines
- group: commercial
  title: ''
  type: Pricing
  url: https://www.soulmachines.com/studio-pricing
- group: start
  title: ''
  type: SignUp
  url: https://workforce.soulmachines.com/auth/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.soulmachines.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.soulmachines.com/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.soulmachines.com/trust-safety
- group: auth
  title: ''
  type: Compliance
  url: https://www.soulmachines.com/trust-safety
- group: build
  href: https://artifacts.apis.io/soul-machines/packages/soul-machines-packages.yml
  title: ''
  type: Packages
  url: packages/soul-machines-packages.yml
- group: build
  href: https://artifacts.apis.io/soul-machines/packages/soul-machines-packages.yml
  title: ''
  type: SDKs
  url: packages/soul-machines-packages.yml
- group: auth
  href: https://artifacts.apis.io/soul-machines/authentication/soul-machines-authentication.yml
  title: ''
  type: Authentication
  url: authentication/soul-machines-authentication.yml
- group: design
  href: https://artifacts.apis.io/soul-machines/conventions/soul-machines-conventions.yml
  title: ''
  type: Conventions
  url: conventions/soul-machines-conventions.yml
- group: design
  href: https://artifacts.apis.io/soul-machines/components/soul-machines-components.yml
  title: ''
  type: Components
  url: components/soul-machines-components.yml
- group: design
  href: https://artifacts.apis.io/soul-machines/lifecycle/soul-machines-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/soul-machines-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/soul-machines/changelog/soul-machines-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/soul-machines-changelog.yml
- group: design
  href: https://artifacts.apis.io/soul-machines/asyncapi/soul-machines-skills-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/soul-machines-skills-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/soul-machines/mcp/soul-machines-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/soul-machines-mcp.yml
- group: agent
  href: https://artifacts.apis.io/soul-machines/llms/soul-machines-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/soul-machines-llms.txt
- group: commercial
  href: https://artifacts.apis.io/soul-machines/terms/soul-machines-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/soul-machines-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/soul-machines/privacy/soul-machines-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/soul-machines-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/soul-machines/eligibility/soul-machines-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/soul-machines-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/soul-machines/data-license/soul-machines-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/soul-machines-data-license.yml
created: '2026-07-17'
description: Soul Machines builds autonomously animated "Digital People" — AI-driven interactive avatars that combine a real-time facial/gesture animation engine with conversational AI so brands can deploy human-like agents for customer experience, sales, education, and health. Developers integrate Digital People through the Web SDK (a JavaScript library that renders and drives a Digital Person in the browser over a WebSocket session to the dh.soulmachines.cloud session server) and the Skills API (a REST/callback contract for building web services that supply the conversational responses a Digital Person speaks). Personas, API keys, and content are configured in DDNA Studio. Soul Machines was founded in Auckland, New Zealand and is a portfolio company of the SoftBank Vision Fund.
finops:
- has_sources: true
  method: derived
  name: Soul Machines Finops
  primary_unit: subscription
  service_category: ''
  slug: soul-machines-finops
  template: false
image: https://github.com/soulmachines.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.soulmachines.com over HTTP; 7 tools listed.
  name: Soul Machines MCP Server
  slug: soul-machines-site
modified: '2026-07-21'
name: Soul Machines
nav: Providers
network: true
overview: 'Soul Machines is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Artificial Intelligence, Digital Humans, and Avatars.


  The Soul Machines catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Soul Machines'' developer surface includes documentation, API reference, getting-started guide, support, pricing, signup flow, authentication, and 22 more developer resources.'
plans:
- name: Soul Machines Plans Pricing
  plan_count: 9
  slug: soul-machines-plans-pricing
- name: Soul Machines Price Estimates
  plan_count: 0
  slug: soul-machines-price-estimates
random_paper: 16
score:
  band: developing
  composite: 42.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 17.9
      score: 18.4
      weight: 0.15
    base: 41.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.99
  coverage:
    artifact_dirs: 23
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 23.3
    discoverability: 75.0
    operational_transparency: 26.2
  previous_composite: 42.0
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/soul-machines/soul-machines-2026-08-17T082005.png
security:
- kind: authentication
  name: Soul Machines Authentication
  slug: soul-machines-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Soul Machines Domain Security
  slug: soul-machines-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: soul-machines
tags:
- Company
- Enterprise
- Artificial Intelligence
- Digital Humans
- Avatars
- Conversational AI
- Customer Experience
- SDK
- Web SDK
website: https://www.soulmachines.com
---
