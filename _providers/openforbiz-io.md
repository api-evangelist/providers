---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: open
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: OFB — OpenForBiz Handoff Agentic Access
  operation_count: 3
  slug: openforbiz-io-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- description: 'Remote Streamable HTTP MCP server exposing five read-only sandbox tools for assessing physical-world handoff needs, finding fictional runners, assessing earning interest, reading the handoff protocol '
  name: OpenForBiz Handoff MCP Server
  slug: openforbiz-handoff-mcp
- baseURL: https://openforbiz.io
  baseurl_source: declared
  description: The Handoff API from OFB — OpenForBiz Handoff, for handoff.
  name: OFB — OpenForBiz Handoff Handoff API
  slug: openforbiz-io-handoff-api
- baseURL: https://openforbiz.io
  baseurl_source: declared
  description: The Runner Interest API from OFB — OpenForBiz Handoff, for runner interest.
  name: OFB — OpenForBiz Handoff Runner Interest API
  slug: openforbiz-io-runner-interest-api
- baseURL: https://openforbiz.io
  baseurl_source: declared
  description: The Runners API from OFB — OpenForBiz Handoff, for runners.
  name: OFB — OpenForBiz Handoff Runners API
  slug: openforbiz-io-runners-api
artifact_total: 13
common:
- group: build
  href: https://artifacts.apis.io/openforbiz-io/integrations/openforbiz-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/openforbiz-io-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/openforbiz-io/agentic-access/openforbiz-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openforbiz-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/openforbiz-io/plans/openforbiz-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openforbiz-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/openforbiz-io/rules/openforbiz-io-rules.yml
  title: ''
  type: Spectral
  url: rules/openforbiz-io-rules.yml
- group: agent
  href: https://artifacts.apis.io/openforbiz-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/openforbiz-io/conventions/openforbiz-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/openforbiz-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/openforbiz-io/sandbox/openforbiz-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/openforbiz-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/openforbiz-io/authentication/openforbiz-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openforbiz-io-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://openforbiz.io/api/status
- group: design
  href: https://artifacts.apis.io/openforbiz-io/lifecycle/openforbiz-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/openforbiz-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/openforbiz-io/errors/openforbiz-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/openforbiz-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/openforbiz-io/conformance/openforbiz-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openforbiz-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/openforbiz-io/llms/openforbiz-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openforbiz-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/openforbiz-io/well-known/openforbiz-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openforbiz-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/openforbiz-io/hosts/openforbiz-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/openforbiz-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/openforbiz-io/vendors/openforbiz-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/openforbiz-io-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://openforbiz.io/sandbox
- group: auth
  href: https://artifacts.apis.io/openforbiz-io/security/openforbiz-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openforbiz-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openforbiz.io/
- group: docs
  title: ''
  type: Documentation
  url: https://openforbiz.io/integrate
- group: docs
  title: ''
  type: APIReference
  url: https://openforbiz.io/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://openforbiz.io/ai-platforms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openforbiz.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://openforbiz.io/api/pricing
created: '2026-12-25'
description: 'OpenForBiz (OFB) is a British Columbia sandbox for proactive AI-to-human handoff: it lets an AI assistant recognise when a user''s goal needs someone to do something in the physical world (collect a parcel, deliver a letter, assemble furniture), assess the opportunity from categorical, non-personal signals, and look up fictional local task runners after explicit permission. It publishes an open handoff protocol, an HTTP API described by OpenAPI, and a remote no-auth MCP server listed in the official MCP Registry as io.openforbiz/handoff. Everything is sandbox only: no live runners, bookings or payments, with a provisional CAD $0.15 fee per completed handoff.'
layout: provider
mcp_servers:
- description: Remote MCP server at openforbiz.io over streamable HTTP; 5 tools listed.
  name: OpenForBiz Handoff Sandbox MCP server
  slug: io-openforbiz-handoff
modified: '2026-12-25'
name: OFB — OpenForBiz Handoff
nav: Providers
network: true
overview: 'OFB — OpenForBiz Handoff publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Handoff API, Runner Interest API, Runners API, and 1 more. Tagged areas include Company, AI Agents, MCP, Human Handoff, and Gig Economy.


  The OFB — OpenForBiz Handoff catalog on APIs.io includes 1 Spectral governance ruleset.


  OFB — OpenForBiz Handoff''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, pricing, and 18 more developer resources.'
plans:
- name: OFB — OpenForBiz Handoff Plans Pricing
  plan_count: 1
  slug: openforbiz-io-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: OFB — OpenForBiz Handoff Rate Limits
  slug: openforbiz-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: OFB — OpenForBiz Handoff API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: openforbiz-io-rules
score:
  band: thin
  composite: 39.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.95
  coverage:
    artifact_dirs: 23
    catalog_earned: 47.5
    catalog_earned_first_party: 8.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 48.0
    developer_ergonomics: 48.3
    discoverability: 71.7
    operational_transparency: 14.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: OFB — OpenForBiz Handoff Authentication
  slug: openforbiz-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: OFB — OpenForBiz Handoff Domain Security
  slug: openforbiz-io-domain-security
  summary_line: TLSv1.3
skill_count: 2
skills:
- name: assess-and-find-runner
  slug: openforbiz-io-assess-and-find-runner
  url: https://artifacts.apis.io/openforbiz-io/skills/openforbiz-io-assess-and-find-runner.md
- name: assess-runner-interest
  slug: openforbiz-io-assess-runner-interest
  url: https://artifacts.apis.io/openforbiz-io/skills/openforbiz-io-assess-runner-interest.md
slug: openforbiz-io
tags:
- Company
- AI Agents
- MCP
- Human Handoff
- Gig Economy
- Errands
- Sandbox
- Canada
website: https://openforbiz.io/
---
