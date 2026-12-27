---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 23.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://pathrail.io/api/v1
  baseurl_source: declared
  description: 'Pathrail Server API: send events and identify people from your backend, manage annotations, goals, funnels, alerts, short links and A/B test assignments, and read every analytics report (overview, bre'
  name: Pathrail API
  slug: pathrail-io-api
- description: 'Remote MCP server (streamable HTTP) giving Claude, Cursor, Windsurf, VS Code and other MCP clients the same reports as the Pathrail dashboard, plus write tools for goals, funnels, alerts, short links '
  name: Pathrail MCP Server
  slug: pathrail-mcp-server
artifact_total: 18
common:
- group: operate
  href: https://artifacts.apis.io/pathrail-io/rate-limits/pathrail-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pathrail-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pathrail-io/plans/pathrail-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pathrail-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pathrail-io/rules/pathrail-io-rules.yml
  title: ''
  type: Spectral
  url: rules/pathrail-io-rules.yml
- group: design
  href: https://artifacts.apis.io/pathrail-io/json-ld/pathrail-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pathrail-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/pathrail-io/vocabulary/pathrail-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pathrail-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pathrail-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pathrail-io/data-model/pathrail-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pathrail-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/pathrail-io/conventions/pathrail-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pathrail-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/pathrail-io/authentication/pathrail-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pathrail-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/pathrail-io/lifecycle/pathrail-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pathrail-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pathrail-io/conformance/pathrail-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pathrail-io-conformance.yml
- group: build
  href: https://artifacts.apis.io/pathrail-io/mcp/pathrail-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/pathrail-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/pathrail-io/mcp/pathrail-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pathrail-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/pathrail-io/hosts/pathrail-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pathrail-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/pathrail-io/integrations/pathrail-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pathrail-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/pathrail-io/packages/pathrail-io-packages.yml
  title: ''
  type: SDKs
  url: packages/pathrail-io-packages.yml
- group: build
  href: https://artifacts.apis.io/pathrail-io/packages/pathrail-io-packages.yml
  title: ''
  type: Packages
  url: packages/pathrail-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/pathrail-io/security/pathrail-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pathrail-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pathrail.io/
- group: docs
  title: ''
  type: Documentation
  url: https://pathrail.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://pathrail.io/docs/api
- group: company
  title: ''
  type: Blog
  url: https://pathrail.io/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pathrail.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pathrail.io/terms
- group: start
  title: ''
  type: SignUp
  url: https://pathrail.io/signup
- group: start
  title: ''
  type: Login
  url: https://pathrail.io/login
- group: commercial
  title: ''
  type: Pricing
  url: https://pathrail.io/#pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://pathrail.io/docs/tracking
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://pathrail.io/data-deletion
- group: other
  title: ''
  type: ExitAssistance
  url: https://pathrail.io/terms
created: '2026-12-25'
description: 'Pathrail is a revenue-focused web analytics service for people who sell online: it ties every payment (Stripe, Lemon Squeezy, Polar) to the visit that led to it, reports revenue by channel, campaign, page and AI assistant, removes bot traffic into a readable ledger, tracks AI crawler visibility from server logs, and offers funnels, short links, A/B tests and alerts. Developers can send events and read every report through a bearer-token Server API at pathrail.io/api/v1, and agents can use its remote MCP server at pathrail.io/api/mcp. Pathrail is part of the Railhq Pass alongside Kickrail, Mailrail and Demorail.'
json_schemas:
- name: GetApiV1ExperimentsResponse
  property_count: 3
  slug: pathrail-io-get-api-v1-experiments-response
- name: GetApiV1StatsExperimentsResponse
  property_count: 6
  slug: pathrail-io-get-api-v1-stats-experiments-response
- name: PatchApiV1LinksIdRequest
  property_count: 3
  slug: pathrail-io-patch-api-v1-links-id-request
- name: PostApiV1EventsRequest
  property_count: 1
  slug: pathrail-io-post-api-v1-events-request
- name: PostApiV1IdentifyRequest
  property_count: 3
  slug: pathrail-io-post-api-v1-identify-request
- name: PostApiV1LinksRequest
  property_count: 4
  slug: pathrail-io-post-api-v1-links-request
jsonld:
- class_count: 8
  name: Pathrail Io Context
  property_count: 21
  slug: pathrail-io-context
layout: provider
mcp_servers:
- description: Remote MCP server giving an agent the same reports as the Pathrail dashboard; with a full key it can also create goals, funnels, alerts and short links, edit and delete links, and add annotations. A r
  name: Pathrail MCP Server
  slug: pathrail-mcp-server
modified: '2026-12-25'
name: Pathrail
nav: Providers
network: true
overview: 'Pathrail publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs. Tagged areas include Company, Analytics, Web Analytics, Revenue Attribution, and Marketing.


  The Pathrail catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pathrail''s developer surface includes authentication, documentation, API reference, engineering blog, signup flow, pricing, getting-started guide, and 23 more developer resources.'
plans:
- name: Pathrail Plans Pricing
  plan_count: 5
  slug: pathrail-io-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 5
  name: Pathrail Rate Limits
  slug: pathrail-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Pathrail API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: pathrail-io-rules
score:
  band: developing
  composite: 44.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 15.1
      score: 27.2
      weight: 0.15
    base: 42.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.36
  coverage:
    artifact_dirs: 22
    catalog_earned: 84.8
    catalog_earned_first_party: 24.0
    catalog_gap: 30.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 50.6
    discoverability: 65.0
    operational_transparency: 28.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Pathrail Authentication
  slug: pathrail-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Pathrail Domain Security
  slug: pathrail-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: manage-short-links
  slug: pathrail-io-manage-short-links
  url: https://artifacts.apis.io/pathrail-io/skills/pathrail-io-manage-short-links.md
- name: read-revenue-reports
  slug: pathrail-io-read-revenue-reports
  url: https://artifacts.apis.io/pathrail-io/skills/pathrail-io-read-revenue-reports.md
- name: send-server-events
  slug: pathrail-io-send-server-events
  url: https://artifacts.apis.io/pathrail-io/skills/pathrail-io-send-server-events.md
slug: pathrail-io
tags:
- Company
- Analytics
- Web Analytics
- Revenue Attribution
- Marketing
- MCP
- AI Visibility
- Bot Detection
website: https://pathrail.io/
---
