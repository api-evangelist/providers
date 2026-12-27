---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read‑only Model Context Protocol (MCP) server providing search, facets, vintage data and product details for ARVI SA's wine catalog.
  name: ARVI Catalog MCP
  slug: arvi-catalog-mcp
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/arvi-ch/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/arvi-ch/llms/arvi-ch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arvi-ch-llms.txt
- group: other
  href: https://artifacts.apis.io/arvi-ch/a2a/arvi-ch-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/arvi-ch-a2a.yml
- group: auth
  href: https://artifacts.apis.io/arvi-ch/well-known/arvi-ch-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/arvi-ch-mcp-security.txt
- group: other
  href: https://artifacts.apis.io/arvi-ch/hosts/arvi-ch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arvi-ch-hosts.yml
- group: other
  href: https://artifacts.apis.io/arvi-ch/vendors/arvi-ch-vendors.yml
  title: ''
  type: Vendors
  url: vendors/arvi-ch-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://arvi.ch/en/terms-conditions
- group: start
  title: ''
  type: SignUp
  url: https://arvi.ch/register?returnUrl=%2F
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://arvi.ch/privacy-policy
- group: auth
  href: https://artifacts.apis.io/arvi-ch/security/arvi-ch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arvi-ch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arvi.ch/
- group: agent
  title: ''
  type: MCPServer
  url: https://mcp.arvi.ch/
- group: agent
  title: ''
  type: WellKnown
  url: https://arvi.ch/.well-known/mcp.json
- group: agent
  title: ''
  type: WellKnown
  url: https://arvi.ch/.well-known/agent-skills/index.json
- group: agent
  title: ''
  type: WellKnown
  url: https://arvi.ch/.well-known/api-catalog
- group: commercial
  href: https://artifacts.apis.io/arvi-ch/terms/arvi-ch-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arvi-ch-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/arvi-ch/privacy/arvi-ch-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arvi-ch-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/arvi-ch/eligibility/arvi-ch-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/arvi-ch-eligibility.yml
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: null
    url: https://mcp.arvi.ch/api/mcp
  - status: 200
    url: https://arvi.ch/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: ARVI SA operates a premium online wine shop offering a curated selection of over 5,000 fine and rare wines from renowned regions such as Bordeaux, Burgundy, and Tuscany. Based in Switzerland, the company provides secure shipping and 24‑hour delivery throughout the country. Customers can browse an extensive catalog, filter by producer, vintage, price, and region, and purchase directly through the website. The platform emphasizes high‑quality service, authenticity guarantees, and a seamless shopping experience for wine enthusiasts and collectors.
image: https://arvi.ch/images/thumbs/0026553_logo.gif
layout: provider
mcp_servers:
- description: ''
  name: ARVI SA MCP Server
  slug: https-mcp-arvi-ch
modified: '2026-11-01'
name: ARVI SA
nav: Providers
network: true
overview: 'ARVI SA is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Wine, E-Commerce, Retail, Switzerland, and Premium.


  ARVI SA''s developer surface includes signup flow and 17 more developer resources.'
plans:
- name: ARVI SA Plans Pricing
  plan_count: 0
  slug: arvi-ch-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: ARVI SA Rate Limits
  slug: arvi-ch-rate-limits
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 16.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.88
  coverage:
    artifact_dirs: 27
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 85.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.9
  provenance:
    conformance: unknown
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arvi-ch/arvi-ch-2026-12-08T192909.png
security:
- kind: authentication
  name: ARVI SA Authentication
  slug: arvi-ch-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: ARVI SA Domain Security
  slug: arvi-ch-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: arvi-wine-catalog
  slug: arvi-ch-wine-catalog
  url: https://artifacts.apis.io/arvi-ch/skills/arvi-ch-wine-catalog.md
slug: arvi-ch
tags:
- Wine
- E-Commerce
- Retail
- Switzerland
- Premium
website: https://arvi.ch/
---
