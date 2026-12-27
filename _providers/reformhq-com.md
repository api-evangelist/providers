---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server for the Reform Documentation site, advertised through an OAuth protected-resource document on docs.reformhq.com. It is OAuth-protected and fronts documentation tha
  name: Reform Documentation MCP
  slug: reform-documentation-mcp
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/reformhq-com/mcp/reformhq-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/reformhq-com-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/reformhq-com/plans/reformhq-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reformhq-com-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.reformhq.com/
- group: auth
  href: https://artifacts.apis.io/reformhq-com/security/reformhq-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/reformhq-com-trust-center.yml
- group: design
  href: https://artifacts.apis.io/reformhq-com/lifecycle/reformhq-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/reformhq-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/reformhq-com/conformance/reformhq-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reformhq-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/reformhq-com/llms/reformhq-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reformhq-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/reformhq-com/well-known/reformhq-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reformhq-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/reformhq-com/hosts/reformhq-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/reformhq-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/reformhq-com/integrations/reformhq-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/reformhq-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/reformhq-com/vendors/reformhq-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/reformhq-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.reformhq.com/
- group: auth
  href: https://artifacts.apis.io/reformhq-com/security/reformhq-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reformhq-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.reformhq.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.reformhq.com/
- group: company
  title: ''
  type: Blog
  url: https://www.reformhq.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.reformhq.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.reformhq.com/
- group: operate
  title: ''
  type: Support
  url: https://support.reformhq.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.reformhq.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.reformhq.com/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.reformhq.com/privacy-policy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://docs.reformhq.com/mcp
  - status: 200
    url: https://www.reformhq.com
  reason: partner-login
  state: gated
created: '2026-12-23'
description: 'Reform (Knowstory, Inc., doing business as Reform; San Francisco, Y Combinator-backed) builds AI agents for high-stakes logistics and trade operations: a platform that connects to a customer''s TMS, ERP and in-house systems, digitizes standard operating procedures and automates freight forwarding, customs brokerage, accounts payable, shipment consolidation, quoting and duty drawback work, with human-in-the-loop review and embeddable dashboards. Programmatic access is listed as a plan feature, but its documentation is access-code gated.'
image: https://cdn.prod.website-files.com/683b2c2507268b0778db41c8/68714eb972c67cd10c98aa32_OpenGraph%20V2.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.reformhq.com requiring OAuth; 1 tool listed.
  name: Reform Documentation MCP
  slug: reform-documentation-mcp
modified: '2026-12-23'
name: Reform
nav: Providers
network: true
overview: 'Reform is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Logistics, Freight Forwarding, Customs Brokerage, and Artificial Intelligence.


  Reform''s developer surface includes documentation, engineering blog, pricing, support, and 18 more developer resources.'
plans:
- name: Reform Plans Pricing
  plan_count: 3
  slug: reformhq-com-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Reform Rate Limits
  slug: reformhq-com-rate-limits
score:
  band: thin
  composite: 31.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 15.1
      score: 27.2
      weight: 0.15
    base: 29.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.52
  coverage:
    artifact_dirs: 12
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 14.3
  provenance:
    conformance: first-party
    mcp: first-party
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
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Reform Domain Security
  slug: reformhq-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Reform Trust Center
  slug: reformhq-com-trust-center
  summary_line: SOC 2 Type 2
slug: reformhq-com
tags:
- Company
- Logistics
- Freight Forwarding
- Customs Brokerage
- Artificial Intelligence
- Automation
- Supply Chain
website: https://www.reformhq.com
---
