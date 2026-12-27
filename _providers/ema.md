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
  band: human-only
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
    event_surface_described: false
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Programmatic access to Ema AI Employees. REST (HTTP/JSON) quickstart plus a gRPC-Web path for advanced endpoints, covering Chat, Workflows, Dashboards, Document Generation, Templates, Triggers and ten
  name: Ema Builder Platform API
  slug: ema-builder-platform-api
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://www.ema.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://builder.ema.ai
- group: docs
  title: ''
  type: Documentation
  url: https://builder.ema.ai
- group: docs
  title: ''
  type: APIReference
  url: https://builder.ema.ai/api-reference/getting-started
- group: start
  title: ''
  type: GettingStarted
  url: https://builder.ema.ai/api-reference/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.ema.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://support.ema.ai
- group: start
  title: ''
  type: Login
  url: https://app.ema.ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ema.ai/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.ema.ai/
- group: auth
  href: https://artifacts.apis.io/ema/authentication/ema-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ema-authentication.yml
- group: design
  href: https://artifacts.apis.io/ema/conventions/ema-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ema-conventions.yml
- group: design
  href: https://artifacts.apis.io/ema/components/ema-components.yml
  title: ''
  type: Components
  url: components/ema-components.yml
- group: agent
  href: https://artifacts.apis.io/ema/llms/ema-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ema-llms.txt
- group: agent
  href: https://artifacts.apis.io/ema/well-known/ema-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ema-well-known.yml
- group: auth
  href: https://artifacts.apis.io/ema/well-known/ema-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ema-security.txt
- group: auth
  href: https://artifacts.apis.io/ema/security/ema-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ema-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ema/security/ema-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ema-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://ema.co/.well-known/security.txt
- group: other
  href: https://artifacts.apis.io/ema/privacy/ema-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ema-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ema/compliance/ema-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ema-compliance.yml
created: '2026-07-17'
description: Ema is an enterprise "AI Employee" platform that builds autonomous agents to automate cross-functional workflows across HR, IT, Finance, customer support and healthcare operations. Its Autopilot builder turns plain-language descriptions into working AI Employees, EmaFusion combines 100+ AI models to optimize accuracy, cost and latency, and 1,000+ prebuilt connectors integrate with enterprise systems. Ema exposes a Builder Platform API (REST/JSON plus a gRPC-Web path) covering AI Employee, Chat, Workflow, Dashboard, Document Generation and tenant-management operations, secured by a two-step API-key to short-lived JWT flow, along with an Embeddable Chat SDK. The company is backed by Accel and Prosus Ventures.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ema.png
layout: provider
modified: '2026-07-19'
name: Ema
nav: Providers
network: true
overview: 'Ema is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Agents, AI Employees, and Automation.


  Ema''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, authentication, and 15 more developer resources.'
random_paper: 27
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 17.9
      score: 26.4
      weight: 0.15
    base: 25.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.18
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 27.2
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 26.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ema/ema-2026-07-25T213219.png
security:
- kind: authentication
  name: Ema Authentication
  slug: ema-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Ema Domain Security
  slug: ema-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ema Vulnerability Disclosure
  slug: ema-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Ema Trust Center
  slug: ema-trust-center
  summary_line: trust center published
slug: ema
tags:
- Company
- Artificial Intelligence
- Agents
- AI Employees
- Automation
- Enterprise
- Workflow Automation
- Conversational AI
website: https://www.ema.ai
---
