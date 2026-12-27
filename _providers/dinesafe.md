---
access_model:
  confidence: low
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 13.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: build
  href: https://artifacts.apis.io/dinesafe/integrations/dinesafe-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/dinesafe-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/dinesafe/plans/dinesafe-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dinesafe-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dinesafe/components/dinesafe-components.yml
  title: ''
  type: Components
  url: components/dinesafe-components.yml
- group: design
  href: https://artifacts.apis.io/dinesafe/conformance/dinesafe-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dinesafe-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dinesafe/llms/dinesafe-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dinesafe-llms.txt
- group: agent
  href: https://artifacts.apis.io/dinesafe/mcp/dinesafe-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dinesafe-mcp.yml
- group: agent
  href: https://artifacts.apis.io/dinesafe/well-known/dinesafe-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dinesafe-well-known.yml
- group: other
  href: https://artifacts.apis.io/dinesafe/hosts/dinesafe-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dinesafe-hosts.yml
- group: other
  href: https://artifacts.apis.io/dinesafe/vendors/dinesafe-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dinesafe-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.dinesafe.com/support/
- group: start
  title: ''
  type: SignUp
  url: https://www.dinesafe.com/sign-up/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.dinesafe.com/dinesafe-knowledge-base/getting-started/llms.txt
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dinesafe.com/
- group: auth
  href: https://artifacts.apis.io/dinesafe/security/dinesafe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dinesafe-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dinesafe.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.dinesafe.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.dinesafe.com/resources/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dinesafe.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dinesafe.com/privacy-policy
created: '2026-12-15'
description: DineSafe (an IWP Health Inc company, Y Combinator S18, founded by Patrick Quade) provides AI-powered food safety and risk management solutions for restaurants, franchisees, food retail and grocery brands. Its platform covers foodborne illness outbreak detection and risk monitoring, data analytics, hazard reporting, compliance support across health jurisdictions, customer engagement and reputation management, drawing on crowdsourced reports from its sister platform iwaspoisoned.com. The dinesafe.org domain redirects to www.dinesafe.com. No public developer API or documentation was found.
image: https://unicorn-images.b-cdn.net/f26ad1ca-4a90-4f84-abb4-c242a03d5bb3?optimizer=gif
layout: provider
mcp_servers:
- description: Documentation MCP server advertised by DineSafe's GitBook-hosted knowledge base ("Agents can also search and read this documentation through its MCP server"). It is a docs-search server provided by th
  name: Dinesafe Knowledge Base Docs MCP Server
  slug: docs-dinesafe-com-dinesafe-knowledge-base-gitbook-mcp
modified: '2026-12-15'
name: DineSafe
nav: Providers
network: true
overview: 'DineSafe is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food Safety, Risk Management, Public Health, and Restaurant.


  DineSafe''s developer surface includes support, signup flow, getting-started guide, documentation, pricing, engineering blog, and 13 more developer resources.'
plans:
- name: DineSafe Plans Pricing
  plan_count: 3
  slug: dinesafe-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: DineSafe Rate Limits
  slug: dinesafe-rate-limits
score:
  band: emerging
  composite: 23.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.19
      facet: regulatory
      mean: 12.1
      score: 10.8
      weight: 0.15
    base: 23.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.56
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.3
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: DineSafe Domain Security
  slug: dinesafe-domain-security
  summary_line: TLSv1.3 · DMARC
slug: dinesafe
tags:
- Company
- Food Safety
- Risk Management
- Public Health
- Restaurant
- Analytics
- Compliance
website: https://www.dinesafe.com/
---
