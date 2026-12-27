---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Plain's Core GraphQL API — the same API the Plain product is built on. Manage customers, companies, tenants, threads, messaging, help center, labels, tiers/SLAs, snippets, tasks, events, and webhook t
  name: Plain Core GraphQL API
  slug: plain-core-graphql-api
artifact_total: 10
asyncapis:
- description: ''
  name: Plain Webhooks
  slug: plain-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/plain/plans/plain-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/plain-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.plain.com/
- group: auth
  href: https://artifacts.apis.io/plain/security/plain-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plain-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.plain.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://www.plain.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.plain.com/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://www.plain.com/docs/graphql/introduction
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/team-plain
- group: company
  title: ''
  type: Blog
  url: https://www.plain.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.plain.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.plain.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.plain.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.plain.com/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.plain.com/legal/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.plain.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.plain.com/changelog
- group: operate
  href: https://artifacts.apis.io/plain/changelog/plain-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/plain-changelog.yml
- group: docs
  href: https://artifacts.apis.io/plain/graphql/plain-schema.graphql
  title: ''
  type: GraphQL
  url: graphql/plain-schema.graphql
- group: auth
  href: https://artifacts.apis.io/plain/authentication/plain-authentication.yml
  title: ''
  type: Authentication
  url: authentication/plain-authentication.yml
- group: design
  href: https://artifacts.apis.io/plain/conventions/plain-conventions.yml
  title: ''
  type: Conventions
  url: conventions/plain-conventions.yml
- group: design
  href: https://artifacts.apis.io/plain/errors/plain-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/plain-error-codes.yml
- group: design
  href: https://artifacts.apis.io/plain/lifecycle/plain-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/plain-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/plain/conformance/plain-conformance.yml
  title: ''
  type: Conformance
  url: conformance/plain-conformance.yml
- group: design
  href: https://artifacts.apis.io/plain/data-model/plain-data-model.yml
  title: ''
  type: DataModel
  url: data-model/plain-data-model.yml
- group: build
  href: https://artifacts.apis.io/plain/packages/plain-packages.yml
  title: ''
  type: Packages
  url: packages/plain-packages.yml
- group: build
  href: https://artifacts.apis.io/plain/packages/plain-packages.yml
  title: ''
  type: SDKs
  url: packages/plain-packages.yml
- group: build
  href: https://artifacts.apis.io/plain/cli/plain-cli.yml
  title: ''
  type: CLI
  url: cli/plain-cli.yml
- group: design
  href: https://artifacts.apis.io/plain/components/plain-components.yml
  title: ''
  type: Components
  url: components/plain-components.yml
- group: agent
  href: https://artifacts.apis.io/plain/mcp/plain-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/plain-mcp.yml
- group: agent
  href: https://artifacts.apis.io/plain/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/plain/asyncapi/plain-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/plain-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/plain/llms/plain-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/plain-llms.txt
- group: auth
  href: https://artifacts.apis.io/plain/security/plain-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/plain-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/plain/terms/plain-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/plain-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/plain/privacy/plain-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/plain-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/plain/compliance/plain-compliance.yml
  title: ''
  type: Attestations
  url: compliance/plain-compliance.yml
- group: other
  href: https://artifacts.apis.io/plain/eligibility/plain-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/plain-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/plain/ai-preferences/plain-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/plain-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/plain/data-license/plain-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/plain-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.plain.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://plain.com/.well-known/agent-skills/index.json
created: '2026-07-17'
description: Plain is a customer support platform for B2B and technical SaaS companies, built entirely on its own public GraphQL API so there is full parity between what the product UI and the API can do. It unifies support across email, chat, Slack, and API-created threads, with customers, companies, tenants, tiers and SLAs, labels, help center articles, snippets, tasks, and events as first-class entities. Developers integrate via a Relay-style GraphQL API (bearer API keys with fine-grained permissions), typed TypeScript and Go SDKs, a CLI, customer-card UI components, HMAC-signed webhooks, a hosted MCP server, and an official agent skill. This profile was enriched from Plain's public developer surface.
finops:
- has_sources: true
  method: derived
  name: Plain Finops
  primary_unit: user
  service_category: ''
  slug: plain-finops
  template: false
image: https://framerusercontent.com/assets/8LkFDsA5X0pauVd2p3tTSJ4AF4s.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.plain.com over HTTP; 30 tools listed.
  name: Plain MCP Server
  slug: plain
modified: '2026-07-20'
name: Plain
nav: Providers
network: true
overview: 'Plain is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Customer Service, Help Desk, Support, and Software-as-a-Service.


  The Plain catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Plain''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, changelog, and 34 more developer resources.'
plans:
- name: Plain Plans Pricing
  plan_count: 3
  slug: plain-plans-pricing
- name: Plain Price Estimates
  plan_count: 0
  slug: plain-price-estimates
random_paper: 12
score:
  band: strong
  composite: 62.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 15.1
      score: 26.7
      weight: 0.15
    base: 60.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.34
  coverage:
    artifact_dirs: 34
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 4.5
    contract_quality: 51.0
    developer_ergonomics: 79.1
    discoverability: 75.0
    operational_transparency: 40.5
  previous_composite: 62.3
  provenance:
    conformance: derived
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/plain/plain-2026-08-17T081255.png
security:
- kind: authentication
  name: Plain Authentication
  slug: plain-authentication
  summary_line: apiKey/oauth2/mutualTLS · 4 schemes
- kind: domain-security
  name: Plain Domain Security
  slug: plain-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Plain Trust Center
  slug: plain-trust-center
  summary_line: trust center published
skill_count: 1
skills:
- name: plain-support
  slug: plain-support
  url: https://artifacts.apis.io/plain/skills/plain-support.md
slug: plain
tags:
- Company
- Customer Service
- Help Desk
- Support
- Software-as-a-Service
- GraphQL
- Webhook
- MCP
- Developer Tools
website: https://www.plain.com/
---
