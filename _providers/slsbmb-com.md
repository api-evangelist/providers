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
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 9.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Outbound outreach platform API documented at the Guides page. No machine‑readable contract was found.
  name: SLSBMB API
  slug: slsbmb-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/slsbmb-com/plans/slsbmb-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/slsbmb-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/slsbmb-com/llms/slsbmb-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/slsbmb-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/slsbmb-com/mcp/slsbmb-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/slsbmb-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/slsbmb-com/well-known/slsbmb-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/slsbmb-com-security.txt
- group: agent
  href: https://artifacts.apis.io/slsbmb-com/well-known/slsbmb-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/slsbmb-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/slsbmb-com/hosts/slsbmb-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/slsbmb-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/slsbmb-com/security/slsbmb-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/slsbmb-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/slsbmb-com/security/slsbmb-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/slsbmb-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://slsbmb.com/
- group: docs
  title: ''
  type: Documentation
  url: https://slsbmb.com/guides/
- group: commercial
  title: ''
  type: Pricing
  url: https://slsbmb.com/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://slsbmb.com/legal/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://slsbmb.com/legal/terms.html
- group: auth
  title: ''
  type: Security
  url: https://slsbmb.com/legal/security.html
- group: operate
  title: ''
  type: Support
  url: https://slsbmb.com/integrations/slack/help/
- group: company
  title: ''
  type: Newsroom
  url: https://slsbmb.com/missions/press/
- group: start
  title: ''
  type: Login
  url: https://sender.slsbmb.com/p/login
coverage:
  checked: '2026-11-25'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec was discoverable on any host.
  evidence:
  - status: 0
    url: https://api.slsbmb.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: SLSBMB AI is a self‑serve outbound outreach platform operated by SLSBMB Limited in Hong Kong. It transforms website visitors into researched contacts and runs AI‑generated email campaigns without sales calls. The service is built on 13 years of agency experience, offers public pricing, and stores data in the EU with encryption. It provides a full stack from lead generation to reply analysis, targeting sales, investors, partners, and more.
image: https://slsbmb.com/assets/og-dark.png
layout: provider
mcp_servers:
- description: Remote MCP server at slsbmb.com.
  name: SLSBMB MCP Server
  slug: slsbmb-com-mcp-yml
modified: '2026-11-24'
name: SLSBMB
nav: Providers
network: true
overview: 'SLSBMB is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Outbound, Outreach, Sales, and Automation.


  SLSBMB''s developer surface includes documentation, pricing, support, and 14 more developer resources.'
plans:
- name: SLSBMB Plans Pricing
  plan_count: 3
  slug: slsbmb-com-plans-pricing
random_paper: 7
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 24.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.99
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 78.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.0
  provenance:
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
security:
- kind: domain-security
  name: SLSBMB Domain Security
  slug: slsbmb-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SLSBMB Vulnerability Disclosure
  slug: slsbmb-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: slsbmb-com
tags:
- Artificial Intelligence
- Outbound
- Outreach
- Sales
- Automation
website: https://slsbmb.com/
---
