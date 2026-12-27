---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
  score: 31.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The DevRev public REST API for managing works (issues/tickets), parts, accounts, articles, conversations, timeline entries, webhooks, and more. Resource-oriented URLs, JSON request/response bodies, PA
  name: DevRev REST API
  slug: devrev-rest-api
artifact_total: 9
asyncapis:
- description: ''
  name: Devrev Webhooks
  slug: devrev-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/devrev/plans/devrev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/devrev-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/devrev/security/devrev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/devrev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://devrev.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.devrev.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.devrev.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.devrev.ai/public/about/for-developers
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.devrev.ai/api-reference/getting-started
- group: company
  title: ''
  type: Blog
  url: https://devrev.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/devrev
- group: commercial
  title: ''
  type: Pricing
  url: https://devrev.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.devrev.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://devrev.ai/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://devrev.ai/legal/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.devrev.ai/
- group: operate
  href: https://artifacts.apis.io/devrev/changelog/devrev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/devrev-changelog.yml
- group: agent
  href: https://artifacts.apis.io/devrev/llms/devrev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/devrev-llms.txt
- group: auth
  href: https://artifacts.apis.io/devrev/authentication/devrev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/devrev-authentication.yml
- group: build
  href: https://artifacts.apis.io/devrev/packages/devrev-packages.yml
  title: ''
  type: Packages
  url: packages/devrev-packages.yml
- group: build
  href: https://artifacts.apis.io/devrev/packages/devrev-packages.yml
  title: ''
  type: SDKs
  url: packages/devrev-packages.yml
- group: build
  href: https://artifacts.apis.io/devrev/cli/devrev-cli.yml
  title: ''
  type: CLI
  url: cli/devrev-cli.yml
- group: agent
  href: https://artifacts.apis.io/devrev/mcp/devrev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/devrev-mcp.yml
- group: design
  href: https://artifacts.apis.io/devrev/components/devrev-components.yml
  title: ''
  type: Components
  url: components/devrev-components.yml
- group: design
  href: https://artifacts.apis.io/devrev/conventions/devrev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/devrev-conventions.yml
- group: operate
  href: https://artifacts.apis.io/devrev/rate-limits/devrev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/devrev-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/devrev/errors/devrev-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/devrev-error-codes.yml
- group: design
  href: https://artifacts.apis.io/devrev/lifecycle/devrev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/devrev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/devrev/conformance/devrev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/devrev-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.devrev.ai/
- group: auth
  href: https://artifacts.apis.io/devrev/security/devrev-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/devrev-trust-center.yml
- group: design
  href: https://artifacts.apis.io/devrev/asyncapi/devrev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/devrev-webhooks.yml
- group: commercial
  href: https://artifacts.apis.io/devrev/terms/devrev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/devrev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/devrev/privacy/devrev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/devrev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/devrev/eligibility/devrev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/devrev-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/devrev/data-license/devrev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/devrev-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/devrev/enterprise-bench
created: '2026-07-17'
description: DevRev is an AI-native platform that unifies customer support, product development, and analytics on a single knowledge graph connecting end users (Rev), builders (Dev), and their work. Its REST API is organized around resource-oriented URLs, accepts and returns JSON, and uses standard HTTP verbs and status codes. Endpoints cover works (issues and tickets), parts (the product hierarchy), accounts, articles and the knowledge base, conversations and timeline entries, tags, schedules, SLAs, surveys, webhooks, and snap-ins (custom automations and apps that extend the platform). Authentication uses Personal Access Tokens (PATs) passed as a Bearer token, and both a stable Public API and an early-access Beta API are published. DevRev also ships first-party SDKs, a Go-based CLI, the embeddable PLuG support widget, and Airdrop (ADaaS) data-sync tooling.
finops:
- has_sources: true
  method: derived
  name: Devrev Finops
  primary_unit: ''
  service_category: ''
  slug: devrev-finops
  template: true
image: https://cdn.sanity.io/images/umrbtih2/production/c7a33aa73687dea1ff37c39c2f8a4f0fc350e0d6-2880x1620.png
layout: provider
mcp_servers:
- description: DevRev ships an official local MCP server as part of the Airdrop/Airsync `chef-cli` toolchain. It is run locally over stdio (not a remote hosted endpoint) and is scoped to Airdrop metadata-mapping dev
  name: Devrev MCP Server
  slug: devrev-airsync-mcp
modified: '2026-07-18'
name: Devrev
nav: Providers
network: true
overview: 'Devrev is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Customer Service, Product Development, Issue Tracking, and Knowledge Base.


  The Devrev catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Devrev''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, changelog, and 28 more developer resources.'
plans:
- name: Devrev Plans Pricing
  plan_count: 3
  slug: devrev-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: Devrev Rate Limits
  slug: devrev-rate-limits
score:
  band: developing
  composite: 52.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 51.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.12
  coverage:
    artifact_dirs: 31
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 72.6
    discoverability: 71.7
    operational_transparency: 38.1
  previous_composite: 52.1
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/devrev/devrev-2026-07-25T211828.png
security:
- kind: authentication
  name: Devrev Authentication
  slug: devrev-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Devrev Domain Security
  slug: devrev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Devrev Trust Center
  slug: devrev-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: devrev
tags:
- Company
- Customer Service
- Product Development
- Issue Tracking
- Knowledge Base
- CRM
- Developer Tools
- Artificial Intelligence
- Webhook
- Automation
website: https://devrev.ai
---
