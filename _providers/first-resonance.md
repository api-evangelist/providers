---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The ION Factory OS GraphQL API. A single GraphQL endpoint for reading and writing manufacturing data in ION: Runs, Procedures, Parts, mBOM/aBOM, inventory, notifications, and webhook subscriptions. Au'
  name: ION GraphQL API
  slug: ion-graphql-api
artifact_total: 10
asyncapis:
- description: ''
  name: First Resonance Webhooks
  slug: first-resonance-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/first-resonance/plans/first-resonance-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/first-resonance-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/first-resonance/security/first-resonance-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/first-resonance-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.firstresonance.io/
- group: company
  title: ''
  type: Website
  url: https://firstresonance.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://manual.firstresonance.io/api
- group: docs
  title: ''
  type: Documentation
  url: https://manual.firstresonance.io/
- group: docs
  title: ''
  type: APIReference
  url: https://manual.firstresonance.io/api/interactive-api-explorer
- group: start
  title: ''
  type: GettingStarted
  url: https://manual.firstresonance.io/api/how-to-create-an-app-with-ion
- group: auth
  href: https://artifacts.apis.io/first-resonance/authentication/first-resonance-authentication.yml
  title: ''
  type: Authentication
  url: authentication/first-resonance-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://www.firstresonance.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.firstresonance.io/plans
- group: start
  title: ''
  type: SignUp
  url: https://app.firstresonance.io/login
- group: operate
  title: ''
  type: Support
  url: https://www.firstresonance.io/contact/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.firstresonance.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.firstresonance.io/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/firstresonance
- group: operate
  title: ''
  type: StatusPage
  url: https://status.firstresonance.io
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.firstresonance.io/changelog
- group: operate
  title: ''
  type: Deprecation
  url: https://manual.firstresonance.io/api/api-change-policy
- group: agent
  href: https://artifacts.apis.io/first-resonance/mcp/first-resonance-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/first-resonance-mcp.yml
- group: design
  href: https://artifacts.apis.io/first-resonance/asyncapi/first-resonance-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/first-resonance-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/first-resonance/well-known/first-resonance-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/first-resonance-well-known.yml
- group: agent
  href: https://artifacts.apis.io/first-resonance/llms/first-resonance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/first-resonance-llms.txt
- group: design
  href: https://artifacts.apis.io/first-resonance/lifecycle/first-resonance-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/first-resonance-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/first-resonance/conventions/first-resonance-conventions.yml
  title: ''
  type: Conventions
  url: conventions/first-resonance-conventions.yml
- group: design
  href: https://artifacts.apis.io/first-resonance/conformance/first-resonance-conformance.yml
  title: ''
  type: Conformance
  url: conformance/first-resonance-conformance.yml
- group: start
  href: https://artifacts.apis.io/first-resonance/sandbox/first-resonance-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/first-resonance-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/first-resonance/changelog/first-resonance-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/first-resonance-changelog.yml
- group: agent
  href: https://artifacts.apis.io/first-resonance/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/first-resonance/security/first-resonance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/first-resonance-domain-security.yml
- group: build
  title: ''
  type: Integrations
  url: https://marketplace.firstresonance.io/
- group: commercial
  href: https://artifacts.apis.io/first-resonance/terms/first-resonance-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/first-resonance-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/first-resonance/privacy/first-resonance-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/first-resonance-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/first-resonance/deprecation/first-resonance-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/first-resonance-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/first-resonance/compliance/first-resonance-compliance.yml
  title: ''
  type: Attestations
  url: compliance/first-resonance-compliance.yml
- group: other
  href: https://artifacts.apis.io/first-resonance/eligibility/first-resonance-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/first-resonance-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/first-resonance/ai-preferences/first-resonance-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/first-resonance-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/first-resonance/data-license/first-resonance-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/first-resonance-data-license.yml
created: '2026-07-17'
description: First Resonance builds ION, a modern Factory Operating System (MES) for companies manufacturing complex hardware in aerospace, defense, robotics, medical devices, and clean energy. ION provides digital work instructions (Procedures and Runs), part and inventory traceability, mBOM/aBOM management, quality and compliance workflows, production scheduling (ION AutoPlan), and analytics. For developers, ION exposes a GraphQL API (api.buildwithion.com) secured with OAuth 2.0 client-credentials API keys, cursor-based (Relay) pagination, webhook subscriptions for realtime events, and a beta hosted MCP server so AI agents can operate the factory system. This profile was enriched from First Resonance's public developer manual.
finops:
- has_sources: true
  method: derived
  name: First Resonance Finops
  primary_unit: ''
  service_category: ''
  slug: first-resonance-finops
  template: true
image: https://www.firstresonance.io/favicon.ico
layout: provider
mcp_servers:
- description: First Resonance publishes an official hosted MCP (Model Context Protocol) server that lets AI agents operate ION Factory OS. It is currently in beta and available on staging only; production is not ye
  name: First Resonance MCP Server
  slug: ion
modified: '2026-07-19'
name: First Resonance
nav: Providers
network: true
overview: 'First Resonance is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Infrastructure, Manufacturing, MES, and Factory Operating System.


  The First Resonance catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  First Resonance''s developer surface includes documentation, API reference, getting-started guide, authentication, engineering blog, pricing, signup flow, and 31 more developer resources.'
plans:
- name: First Resonance Plans Pricing
  plan_count: 3
  slug: first-resonance-plans-pricing
random_paper: 35
score:
  band: developing
  composite: 52.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 51.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.99
  coverage:
    artifact_dirs: 34
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 52.4
  previous_composite: 52.0
  provenance:
    conformance: derived
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/first-resonance/first-resonance-2026-07-25T214610.png
security:
- kind: authentication
  name: First Resonance Authentication
  slug: first-resonance-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: First Resonance Domain Security
  slug: first-resonance-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: First Resonance Trust Center
  slug: first-resonance-trust-center
  summary_line: SOC 2, FedRAMP, GDPR, FIPS 140
skill_count: 2
skills:
- name: Authenticate to ION and run a paginated GraphQL query
  slug: first-resonance-authenticate-and-query
  url: https://artifacts.apis.io/first-resonance/skills/first-resonance-authenticate-and-query.md
- name: Subscribe to ION realtime webhooks
  slug: first-resonance-subscribe-to-webhooks
  url: https://artifacts.apis.io/first-resonance/skills/first-resonance-subscribe-to-webhooks.md
slug: first-resonance
tags:
- Company
- Infrastructure
- Manufacturing
- MES
- Factory Operating System
- Hardware
- Aerospace
- GraphQL
- Traceability
- Supply Chain
website: https://firstresonance.io
---
