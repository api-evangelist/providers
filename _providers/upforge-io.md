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
    well_known_catalog: true
  schema_version: '0.2'
  score: 6.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Upforge provides API endpoints for its MCP services as documented on its site.
  name: Upforge API
  slug: upforge-api
artifact_total: 5
common:
- group: auth
  title: ''
  type: Security
  url: https://upforge.io/security-policy/
- group: commercial
  href: https://artifacts.apis.io/upforge-io/plans/upforge-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/upforge-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/upforge-io/llms/upforge-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/upforge-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/upforge-io/mcp/upforge-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/upforge-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/upforge-io/well-known/upforge-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/upforge-io-security.txt
- group: agent
  href: https://artifacts.apis.io/upforge-io/well-known/upforge-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/upforge-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/upforge-io/hosts/upforge-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/upforge-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/upforge-io/vendors/upforge-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/upforge-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://upforge.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://upforge.io/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://upforge.io/theforge/news/vibe-coding-supabase-security
- group: docs
  title: ''
  type: Documentation
  url: https://upforge.io/theforge/guides/ssr-vs-ssg-vs-csr
- group: auth
  href: https://artifacts.apis.io/upforge-io/security/upforge-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/upforge-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/upforge-io/security/upforge-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/upforge-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://upforge.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://upforge.io/pricing
coverage:
  checked: '2026-11-27'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found; only an MCP endpoint returned 405 to GET.
  evidence:
  - status: 405
    url: https://upforge.io/api/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: Upforge is a custom software, web design, and AI automation agency based in Cincinnati, Ohio. They build high‑performance websites, web applications, and intelligent automation systems for established businesses, focusing on measurable revenue growth. Their services span web development, performance optimization, AI‑driven workflow automation, and full‑stack application engineering, targeting industries such as legal, real‑estate, healthcare, e‑commerce, and SaaS.
image: https://upforge.io/og-forge.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at upforge.io.
  name: Upforge MCP Server
  slug: upforge-io-mcp-yml
modified: '2026-11-27'
name: Upforge
nav: Providers
network: true
overview: 'Upforge is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web Development, AI Automation, Custom Software, and Cincinnati.


  Upforge''s developer surface includes documentation, pricing, and 14 more developer resources.'
plans:
- name: Upforge Plans Pricing
  plan_count: 7
  slug: upforge-io-plans-pricing
random_paper: 21
score:
  band: emerging
  composite: 20.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 19.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.75
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 78.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Upforge Domain Security
  slug: upforge-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Upforge Vulnerability Disclosure
  slug: upforge-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: upforge-io
tags:
- Company
- Web Development
- AI Automation
- Custom Software
- Cincinnati
website: https://upforge.io/
---
