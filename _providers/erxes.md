---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: true
  source:
  - https://erxes.io/pricing/self-service/frontline
  - https://erxes.io/pricing/community-edition
  - https://erxes.io/auth/signup
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: signal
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL Federation API powering the erxes XOS platform. An Apollo Router gateway federates one subgraph per plugin — core (contacts, companies, products, tags, documents, brands, organization structur
  name: Erxes GraphQL API
  slug: graphql-api
artifact_total: 11
asyncapis:
- description: ''
  name: Erxes Webhooks
  slug: erxes-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/erxes/security/erxes-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/erxes-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://erxes.io
- group: docs
  title: ''
  type: Documentation
  url: https://erxes.io/docs/introduction
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.erxes.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.erxes.io/self-hosting
- group: docs
  title: ''
  type: APIReference
  url: https://github.com/erxes/erxes-skills/blob/main/agent-plugin/erxes-next/erxes-graphql-api.md
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/erxes
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/erxeshq
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/erxes
- group: company
  title: ''
  type: Blog
  url: https://erxes.io/blogs
- group: operate
  title: ''
  type: Support
  url: https://erxes.io/discussions
- group: operate
  title: ''
  type: Community
  url: https://discord.com/invite/aaGzy3gQK5
- group: operate
  title: ''
  type: Roadmap
  url: https://erxes.io/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://erxes.io/pricing/self-service/frontline
- group: start
  title: ''
  type: SignUp
  url: https://erxes.io/auth/signup
- group: start
  title: ''
  type: Login
  url: https://erxes.io/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://erxes.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://erxes.io/legal/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.erxes.io
- group: auth
  title: ''
  type: Security
  url: https://github.com/erxes/erxes/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/erxes/security/erxes-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/erxes-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/erxes/plans/erxes-plans.md
  title: ''
  type: Plans
  url: plans/erxes-plans.md
- group: commercial
  href: https://artifacts.apis.io/erxes/plans/erxes-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/erxes-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/erxes/rate-limits/erxes-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/erxes-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/erxes/finops/erxes-finops.md
  title: ''
  type: FinOps
  url: finops/erxes-finops.md
- group: build
  href: https://artifacts.apis.io/erxes/packages/erxes-packages.yml
  title: ''
  type: Packages
  url: packages/erxes-packages.yml
- group: build
  href: https://artifacts.apis.io/erxes/packages/erxes-packages.yml
  title: ''
  type: SDKs
  url: packages/erxes-packages.yml
- group: build
  href: https://artifacts.apis.io/erxes/cli/erxes-cli.yml
  title: ''
  type: CLI
  url: cli/erxes-cli.yml
- group: design
  href: https://artifacts.apis.io/erxes/components/erxes-components.yml
  title: ''
  type: Components
  url: components/erxes-components.yml
- group: auth
  href: https://artifacts.apis.io/erxes/authentication/erxes-authentication.yml
  title: ''
  type: Authentication
  url: authentication/erxes-authentication.yml
- group: auth
  href: https://artifacts.apis.io/erxes/scopes/erxes-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/erxes-scopes.yml
- group: design
  href: https://artifacts.apis.io/erxes/conventions/erxes-conventions.yml
  title: ''
  type: Conventions
  url: conventions/erxes-conventions.yml
- group: design
  href: https://artifacts.apis.io/erxes/errors/erxes-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/erxes-error-codes.yml
- group: design
  href: https://artifacts.apis.io/erxes/lifecycle/erxes-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/erxes-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/erxes/changelog/erxes-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/erxes-changelog.yml
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://github.com/erxes/erxes/blob/main/CHANGELOG.md
- group: design
  href: https://artifacts.apis.io/erxes/conformance/erxes-conformance.yml
  title: ''
  type: Conformance
  url: conformance/erxes-conformance.yml
- group: design
  href: https://artifacts.apis.io/erxes/data-model/erxes-data-model.yml
  title: ''
  type: DataModel
  url: data-model/erxes-data-model.yml
- group: design
  href: https://artifacts.apis.io/erxes/asyncapi/erxes-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/erxes-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/erxes/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/erxes/llms/erxes-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/erxes-llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/erxes/erxes-dev-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/erxes/frontline-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/erxes/Retail-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/erxes/create-erxes-plugin
created: 2026-06-14
description: Open-source Experience Operating System (XOS) that unifies marketing, sales, operations and support in one self-hostable platform, positioned as a replacement for HubSpot, Zendesk, Linear and Wix. The machine surface is a GraphQL Federation API served by an Apollo Router gateway — there is no REST API and no OpenAPI — covering contacts, companies, products, tags, documents, brands, organization structure, team members and automations in the core subgraph, plus sales, frontline (inbox/tickets), operation (projects/tasks/cycles) and block plugin subgraphs. Authentication is OAuth 2.0 Device Authorization Grant with per-tenant clients and a documented 34-scope vocabulary. erxes ships the Community Edition under AGPL-3.0 alongside a proprietary Enterprise Edition, publishes its own agent plugin and agent skills, and releases roughly once per merge day.
finops:
- has_sources: true
  method: derived
  name: Erxes Finops
  primary_unit: organization
  service_category: ''
  slug: erxes-finops
  template: false
graphqls:
- description: 'Erxes is an open-source experience operating system (XOS) built on a GraphQL Federation architecture using Apollo Router. The API is organized as a microservices monorepo where each plugin (contacts, '
  name: Erxes GraphQL API
  slug: erxes-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/erxes.png
layout: provider
modified: '2026-08-13'
name: Erxes
nav: Providers
network: true
overview: 'Erxes is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include GraphQL, CRM, Customer Experience, Open Source, and Marketing Automation.


  The Erxes catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Erxes'' developer surface includes documentation, getting-started guide, API reference, engineering blog, support, pricing, signup flow, and 38 more developer resources.'
plans:
- name: Erxes Plans Pricing
  plan_count: 7
  slug: erxes-plans-pricing
- name: Erxes Price Estimates
  plan_count: 0
  slug: erxes-price-estimates
random_paper: 31
rate_limits:
- limit_count: 2
  name: Erxes Rate Limits
  slug: erxes-rate-limits
scopes:
- name: Erxes Scopes
  scope_count: 34
  slug: erxes-scopes
  summary_line: 34 scopes · deviceCode
score:
  band: strong
  composite: 63.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    base: 59.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.17
  coverage:
    artifact_dirs: 31
    catalog_earned: 60.0
    catalog_earned_first_party: 20.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 4.5
    contract_quality: 46.9
    developer_ergonomics: 79.1
    discoverability: 73.2
    operational_transparency: 78.6
  previous_composite: 63.2
  provenance:
    conformance: derived
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/erxes/erxes-2026-06-20T180818.png
security:
- kind: authentication
  name: Erxes Authentication
  slug: erxes-authentication
  summary_line: oauth2/http · 5 schemes
- kind: domain-security
  name: Erxes Domain Security
  slug: erxes-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Erxes Vulnerability Disclosure
  slug: erxes-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: erxes
tags:
- GraphQL
- CRM
- Customer Experience
- Open Source
- Marketing Automation
- Sales Pipeline
- Help Desk
- Ticketing
- Team Inbox
- Self-Hosted
- Apollo Federation
- Project Management
- Knowledge Base
- Webhook
- Agent Skills
website: https://erxes.io
---
