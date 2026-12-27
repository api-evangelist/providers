---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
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
    mcp_registry_listing: hosted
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public MCP server (JSON-RPC 2.0 over HTTP POST, no account or API key) documented in CommercialBuses' llms.txt. Its 13 tools search the buses dealers list for sale, fetch one listing, send a buyer's b
  name: CommercialBuses MCP Server
  slug: commercialbuses-mcp-server
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/commercialbuses-com/plans/commercialbuses-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/commercialbuses-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/commercialbuses-com/conventions/commercialbuses-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/commercialbuses-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/commercialbuses-com/authentication/commercialbuses-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/commercialbuses-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/commercialbuses-com/llms/commercialbuses-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/commercialbuses-com-llms.txt
- group: other
  href: https://artifacts.apis.io/commercialbuses-com/a2a/commercialbuses-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/commercialbuses-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/commercialbuses-com/mcp/commercialbuses-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/commercialbuses-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/commercialbuses-com/hosts/commercialbuses-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/commercialbuses-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/commercialbuses-com/integrations/commercialbuses-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/commercialbuses-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/commercialbuses-com/vendors/commercialbuses-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/commercialbuses-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/commercialbuses-com/security/commercialbuses-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/commercialbuses-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://commercialbuses.com/
- group: start
  title: ''
  type: Login
  url: https://commercialbuses.com/sign-in
- group: operate
  title: ''
  type: Support
  url: https://commercialbuses.com/contact
- group: operate
  title: ''
  type: FAQ
  url: https://commercialbuses.com/faq
- group: agent
  title: ''
  type: LLMsTxt
  url: https://commercialbuses.com/llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://commercialbuses.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://commercialbuses.com/privacy
- group: commercial
  href: https://artifacts.apis.io/commercialbuses-com/terms/commercialbuses-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/commercialbuses-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/commercialbuses-com/privacy/commercialbuses-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/commercialbuses-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/commercialbuses-com/eligibility/commercialbuses-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/commercialbuses-com-eligibility.yml
created: '2026-11-04'
description: CommercialBuses (CommercialBuses.com) is a U.S. marketplace for finding a commercial bus. Buyers such as churches, schools, companies and transport operators search school, shuttle, cutaway, transit, charter, paratransit, wheelchair-van and limo bus listings from dealers across the U.S. for free. They send a request about a bus and are connected directly with the dealer selling it. Dealers list their inventory for free. The company does not take title to vehicles or hold buyer funds. Its llms.txt also documents a public MCP server at https://commercialbuses.com/api/mcp, which needs no account or API key.
image: https://commercialbuses.com/icon-192.png
layout: provider
mcp_servers:
- description: Public MCP server run by CommercialBuses (JSON-RPC 2.0 over HTTP POST, no account or API key), documented in its llms.txt. Live initialize reports serverInfo commercialbuses 1.3.0, protocolVersion 202
  name: CommercialBuses MCP Server
  slug: commercialbuses-mcp-server
modified: '2026-11-04'
name: CommercialBuses
nav: Providers
network: true
overview: 'CommercialBuses is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Commercial Buses, Vehicle Marketplace, Transportation, and Dealers.


  CommercialBuses'' developer surface includes authentication, support, FAQ, and 17 more developer resources.'
plans:
- name: CommercialBuses Plans Pricing
  plan_count: 2
  slug: commercialbuses-com-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: CommercialBuses Rate Limits
  slug: commercialbuses-com-rate-limits
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 18.4
      score: 15.2
      weight: 0.15
    base: 23.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.2
  coverage:
    artifact_dirs: 17
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CommercialBuses Authentication
  slug: commercialbuses-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: CommercialBuses Domain Security
  slug: commercialbuses-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: commercialbuses-com
tags:
- Company
- Commercial Buses
- Vehicle Marketplace
- Transportation
- Dealers
- School Buses
- MCP
website: https://commercialbuses.com/
---
