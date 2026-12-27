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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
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
  score: 23.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: GYSM Agentic Access
  operation_count: 2
  slug: gysm-io-agentic-access
  summary_line: 2 operations · 2 acting
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server. Without a key it plans apps and online stores, lists use cases, compares AI app builders, returns builder links and GYSM plans, and lets shoppers' agents find GYSM s
  name: GYSM MCP Server
  slug: gysm-mcp-server
- baseURL: https://www.gysm.io
  baseurl_source: declared
  description: The Blueprint API from GYSM, for blueprint.
  name: GYSM Blueprint API
  slug: gysm-io-blueprint-api
- baseURL: https://www.gysm.io
  baseurl_source: declared
  description: The Generate API from GYSM, for generate.
  name: GYSM Generate API
  slug: gysm-io-generate-api
artifact_total: 12
common:
- group: build
  href: https://artifacts.apis.io/gysm-io/mcp/gysm-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/gysm-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/gysm-io/agentic-access/gysm-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gysm-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/gysm-io/rate-limits/gysm-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gysm-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gysm-io/plans/gysm-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gysm-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gysm-io/rules/gysm-io-rules.yml
  title: ''
  type: Spectral
  url: rules/gysm-io-rules.yml
- group: agent
  href: https://artifacts.apis.io/gysm-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/gysm-io/changelog/gysm-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gysm-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/gysm-io/conventions/gysm-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gysm-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/gysm-io/lifecycle/gysm-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gysm-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gysm-io/errors/gysm-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gysm-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gysm-io/conformance/gysm-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gysm-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gysm-io/llms/gysm-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gysm-io-llms.txt
- group: other
  href: https://artifacts.apis.io/gysm-io/hosts/gysm-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/gysm-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/gysm-io/integrations/gysm-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/gysm-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/gysm-io/vendors/gysm-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/gysm-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/gysm-io/authentication/gysm-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gysm-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.gysm.io/
- group: auth
  href: https://artifacts.apis.io/gysm-io/security/gysm-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gysm-io-domain-security.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gysm.io/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.gysm.io/changelog
- group: operate
  title: ''
  type: Roadmap
  url: https://www.gysm.io/roadmap
- group: operate
  title: ''
  type: Support
  url: https://www.gysm.io/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gysm.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gysm.io/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://www.gysm.io/blueprint
- group: other
  title: ''
  type: AITransparency
  url: https://www.gysm.io/terms
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.gysm.io/support
- group: other
  title: ''
  type: NoticeAndAction
  url: https://www.gysm.io/changelog
created: '2026-12-25'
description: 'GYSM is an AI no-code app builder for founders and non-developers: describe an app, site or online store in plain English and the GYSM Agent builds it in a cloud sandbox, shows a live preview and publishes it to a name.gysm.io address, asking for approval before deploys, database changes or custom domains. It publishes a small OpenAPI (a free, keyless idea planner and a keyed app-generation endpoint) and a remote Streamable HTTP MCP server, listed in the MCP registry as GYSM App and Store Builder, whose tools plan apps, compare AI app builders, run GYSM online stores and let shoppers'' agents find stores and start Stripe checkouts.'
layout: provider
mcp_servers:
- description: Remote MCP server at www.gysm.io over streamable HTTP requiring an API key; 22 tools listed.
  name: GYSM MCP Server
  slug: gysm-mcp-server
modified: '2026-12-25'
name: GYSM
nav: Providers
network: true
overview: 'GYSM publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Blueprint API, Generate API, and 1 more. Tagged areas include AI App Builder, No-Code, Website Builder, E-Commerce, and Online Store.


  The GYSM catalog on APIs.io includes 1 Spectral governance ruleset.


  GYSM''s developer surface includes changelog, authentication, pricing, support, getting-started guide, and 23 more developer resources.'
plans:
- name: GYSM Plans Pricing
  plan_count: 2
  slug: gysm-io-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 2
  name: GYSM Rate Limits
  slug: gysm-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: GYSM API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: gysm-io-rules
score:
  band: developing
  composite: 47.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.79
      facet: regulatory
      mean: 17.9
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.53
  coverage:
    artifact_dirs: 21
    catalog_earned: 55.5
    catalog_earned_first_party: 16.0
    catalog_gap: 59.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 63.3
    developer_ergonomics: 39.0
    discoverability: 71.7
    operational_transparency: 38.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: GYSM Authentication
  slug: gysm-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: GYSM Domain Security
  slug: gysm-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: gysm-build-an-app
  slug: gysm-io-build-an-app
  url: https://artifacts.apis.io/gysm-io/skills/gysm-io-build-an-app.md
- name: gysm-plan-an-app
  slug: gysm-io-plan-an-app
  url: https://artifacts.apis.io/gysm-io/skills/gysm-io-plan-an-app.md
slug: gysm-io
tags:
- AI App Builder
- No-Code
- Website Builder
- E-Commerce
- Online Store
- MCP
- Generative AI
- Agent-Native
website: https://www.gysm.io/
---
