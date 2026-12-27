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
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 39
  human_in_the_loop: 0
  name: ThirdLayer Agentic Access
  operation_count: 78
  slug: thirdlayer-agentic-access
  summary_line: 78 operations · 39 acting
api_count: 1
apis:
- baseURL: https://app.joindex.com
  baseurl_source: declared
  description: 'Personal and shared agents: settings, automations, files, sharing, members and runs.'
  name: ThirdLayer Agents API
  slug: thirdlayer-agents-api
- baseURL: https://app.joindex.com
  baseurl_source: declared
  description: Cards agents make for people to answer or snooze.
  name: ThirdLayer Cards API
  slug: thirdlayer-cards-api
- baseURL: https://app.joindex.com
  baseurl_source: declared
  description: Synced source datasets and raw rows under caller RLS.
  name: ThirdLayer Datasets API
  slug: thirdlayer-datasets-api
- baseURL: https://app.joindex.com
  baseurl_source: declared
  description: Authenticated user, workspace, and OAuth discovery.
  name: ThirdLayer Identity API
  slug: thirdlayer-identity-api
- baseURL: https://app.joindex.com
  baseurl_source: declared
  description: Reference files agents read, shared or your own.
  name: ThirdLayer Knowledge API
  slug: thirdlayer-knowledge-api
- baseURL: https://app.joindex.com
  baseurl_source: declared
  description: Workspace object types and fields.
  name: ThirdLayer Objects API
  slug: thirdlayer-objects-api
- baseURL: https://app.joindex.com
  baseurl_source: declared
  description: Timeline observations, notes, and discovered observation types.
  name: ThirdLayer Observations API
  slug: thirdlayer-observations-api
- baseURL: https://app.joindex.com
  baseurl_source: declared
  description: Tool calls waiting for approval, to review, approve, or reject.
  name: ThirdLayer Pending Actions API
  slug: thirdlayer-pending-actions-api
- baseURL: https://app.joindex.com
  baseurl_source: declared
  description: Query, aggregate, create, update, merge, and restore records.
  name: ThirdLayer Records API
  slug: thirdlayer-records-api
- baseURL: https://app.joindex.com
  baseurl_source: declared
  description: The connected apps an agent may use when it runs as you.
  name: ThirdLayer Scopes API
  slug: thirdlayer-scopes-api
- baseURL: https://app.joindex.com
  baseurl_source: declared
  description: Read-only PostgreSQL schema introspection and queries.
  name: ThirdLayer SQL API
  slug: thirdlayer-sql-api
- baseURL: https://app.joindex.com
  baseurl_source: declared
  description: Saved workspace views and row queries.
  name: ThirdLayer Views API
  slug: thirdlayer-views-api
artifact_total: 30
common:
- group: agent
  href: https://artifacts.apis.io/thirdlayer/agentic-access/thirdlayer-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/thirdlayer-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/thirdlayer/plans/thirdlayer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/thirdlayer-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/thirdlayer/rules/thirdlayer-rules.yml
  title: ''
  type: Spectral
  url: rules/thirdlayer-rules.yml
- group: design
  href: https://artifacts.apis.io/thirdlayer/json-ld/thirdlayer-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/thirdlayer-context.jsonld
- group: design
  href: https://artifacts.apis.io/thirdlayer/vocabulary/thirdlayer-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/thirdlayer-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/thirdlayer/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/thirdlayer/data-model/thirdlayer-data-model.yml
  title: ''
  type: DataModel
  url: data-model/thirdlayer-data-model.yml
- group: design
  href: https://artifacts.apis.io/thirdlayer/conventions/thirdlayer-conventions.yml
  title: ''
  type: Conventions
  url: conventions/thirdlayer-conventions.yml
- group: auth
  href: https://artifacts.apis.io/thirdlayer/scopes/thirdlayer-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/thirdlayer-scopes.yml
- group: design
  href: https://artifacts.apis.io/thirdlayer/errors/thirdlayer-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/thirdlayer-problem-types.yml
- group: design
  href: https://artifacts.apis.io/thirdlayer/conformance/thirdlayer-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thirdlayer-conformance.yml
- group: agent
  href: https://artifacts.apis.io/thirdlayer/well-known/thirdlayer-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thirdlayer-well-known.yml
- group: other
  href: https://artifacts.apis.io/thirdlayer/hosts/thirdlayer-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/thirdlayer-hosts.yml
- group: build
  href: https://artifacts.apis.io/thirdlayer/integrations/thirdlayer-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/thirdlayer-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/thirdlayer/vendors/thirdlayer-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/thirdlayer-vendors.yml
- group: build
  href: https://artifacts.apis.io/thirdlayer/packages/thirdlayer-packages.yml
  title: ''
  type: SDKs
  url: packages/thirdlayer-packages.yml
- group: build
  href: https://artifacts.apis.io/thirdlayer/packages/thirdlayer-packages.yml
  title: ''
  type: Packages
  url: packages/thirdlayer-packages.yml
- group: auth
  href: https://artifacts.apis.io/thirdlayer/authentication/thirdlayer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/thirdlayer-authentication.yml
- group: auth
  href: https://artifacts.apis.io/thirdlayer/security/thirdlayer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thirdlayer-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thirdlayer.inc
- group: company
  title: ''
  type: Blog
  url: https://www.thirdlayer.inc/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.thirdlayer.inc/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.thirdlayer.inc/terms-of-use
- group: docs
  title: ''
  type: Documentation
  url: https://docs.joindex.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.joindex.com/pricing
- group: company
  title: ''
  type: Careers
  url: https://www.thirdlayer.inc/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/thirdlayerinc/
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/TYzCjwsTnT
- group: other
  title: ''
  type: X
  url: https://x.com/dexbythirdlayer
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.thirdlayer.inc/privacy-policy
created: '2026-12-24'
description: 'ThirdLayer (Thirdlayer, Inc., Y Combinator-backed) builds Dex, an AI workspace and internal agent factory for operators: it ingests Gmail, Slack, Notion, Salesforce, calendar and messaging activity into an operational graph and knowledge manual, then generates agents, workflows, skills and evaluations that act across those tools with human approvals. Dex exposes a public REST API (records, observations, datasets, read-only SQL, views, agents, knowledge files, cards and pending actions) through the official @thirdlayer/dex TypeScript SDK, authenticated with personal API keys or OAuth 2.1, and an MCP surface configured in Dex settings.'
image: https://joindex.com/og/og.webp
json_schemas:
- name: AgentCard
  property_count: 10
  slug: thirdlayer-agent-card
- name: Agent
  property_count: 9
  slug: thirdlayer-agent
- name: Card
  property_count: 20
  slug: thirdlayer-card
- name: PendingAction
  property_count: 21
  slug: thirdlayer-pending-action
- name: RecordAggregation
  property_count: 0
  slug: thirdlayer-record-aggregation
- name: View
  property_count: 12
  slug: thirdlayer-view
jsonld:
- class_count: 18
  name: Thirdlayer Context
  property_count: 98
  slug: thirdlayer-context
layout: provider
modified: '2026-12-24'
name: ThirdLayer
nav: Providers
network: true
overview: 'ThirdLayer publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Agents API, Cards API, Datasets API, and 9 more. Tagged areas include Company, Artificial Intelligence, AI Agents, Workflow Automation, and Knowledge Management.


  The ThirdLayer catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ThirdLayer''s developer surface includes authentication, engineering blog, documentation, pricing, and 26 more developer resources.'
plans:
- name: ThirdLayer Plans Pricing
  plan_count: 5
  slug: thirdlayer-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: ThirdLayer Rate Limits
  slug: thirdlayer-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: ThirdLayer API Rules
  rule_count: 50
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 8
  slug: thirdlayer-rules
scopes:
- name: ThirdLayer Scopes
  scope_count: 7
  slug: thirdlayer-scopes
  summary_line: 7 scopes
score:
  band: developing
  composite: 46.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.63
      facet: regulatory
      mean: 15.1
      score: 32.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.83
  coverage:
    artifact_dirs: 25
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 72.5
    developer_ergonomics: 36.6
    discoverability: 66.1
    operational_transparency: 0.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ThirdLayer Authentication
  slug: thirdlayer-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: ThirdLayer Domain Security
  slug: thirdlayer-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: thirdlayer-create-object-with-fields
  slug: thirdlayer-create-object-with-fields
  url: https://artifacts.apis.io/thirdlayer/skills/thirdlayer-create-object-with-fields.md
- name: thirdlayer-datasets-query
  slug: thirdlayer-datasets-query
  url: https://artifacts.apis.io/thirdlayer/skills/thirdlayer-datasets-query.md
- name: thirdlayer-review-cards
  slug: thirdlayer-review-cards
  url: https://artifacts.apis.io/thirdlayer/skills/thirdlayer-review-cards.md
- name: thirdlayer-view-query
  slug: thirdlayer-view-query
  url: https://artifacts.apis.io/thirdlayer/skills/thirdlayer-view-query.md
slug: thirdlayer
tags:
- Company
- Artificial Intelligence
- AI Agents
- Workflow Automation
- Knowledge Management
- MCP
- Productivity
website: https://thirdlayer.inc
---
