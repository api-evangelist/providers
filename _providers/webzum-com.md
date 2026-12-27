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
  band: human-only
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: WebZum provides an AI‑powered website builder platform with an API for managing sites, content, and marketing assets.
  name: WebZum API
  slug: webzum-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/webzum-com/plans/webzum-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/webzum-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/webzum-com/security/webzum-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/webzum-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/webzum-com/llms/webzum-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/webzum-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/webzum-com/mcp/webzum-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/webzum-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/webzum-com/well-known/webzum-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/webzum-com-security.txt
- group: agent
  href: https://artifacts.apis.io/webzum-com/well-known/webzum-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/webzum-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/webzum-com/hosts/webzum-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/webzum-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/webzum-com/vendors/webzum-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/webzum-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://webzum.com/auth/login
- group: company
  title: ''
  type: Blog
  url: https://webzum.com/blog
- group: auth
  href: https://artifacts.apis.io/webzum-com/security/webzum-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/webzum-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/webzum-com/security/webzum-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/webzum-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://webzum.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://webzum.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://webzum.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://webzum.com/terms
coverage:
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract is published; attempts to fetch common spec URLs on the API host returned 404.
  evidence:
  - status: 404
    url: https://api.webzum.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: WebZum is an AI‑powered website builder that creates agency‑grade sites in minutes, automatically generating Google ads and SEO to drive leads. It supports multiple languages, offers free domain inclusion, unlimited edits, and a 30‑day money‑back guarantee. Targeted at small businesses such as restaurants, law firms, salons, contractors, and agencies, WebZum provides AI chat assistance, automatic ad setup, and a subscription model starting at $19 per month.
image: https://webzum.com/sharing-image.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at webzum.com.
  name: WebZum MCP Server
  slug: webzum-com-mcp-yml
modified: '2026-11-28'
name: WebZum
nav: Providers
network: true
overview: 'WebZum is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Website Builder, Marketing, Small Business, and Software-as-a-Service.


  WebZum''s developer surface includes engineering blog, pricing, and 14 more developer resources.'
plans:
- name: WebZum Plans Pricing
  plan_count: 2
  slug: webzum-com-plans-pricing
random_paper: 30
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 20.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.47
  coverage:
    artifact_dirs: 11
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: WebZum Domain Security
  slug: webzum-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: WebZum Vulnerability Disclosure
  slug: webzum-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: webzum-com
tags:
- Artificial Intelligence
- Website Builder
- Marketing
- Small Business
- Software-as-a-Service
website: https://webzum.com/
---
