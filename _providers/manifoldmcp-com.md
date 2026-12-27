---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Manifold provides a Marketing Data Connector (MCP) API for AI agents to access SEO, keyword, backlink, social media, ad library data and company lookups.
  name: Manifold MCP API
  slug: manifold-mcp-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/manifoldmcp-com/plans/manifoldmcp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/manifoldmcp-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/manifoldmcp-com/conventions/manifoldmcp-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/manifoldmcp-com-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://www.manifoldmcp.com/contact
- group: auth
  href: https://artifacts.apis.io/manifoldmcp-com/authentication/manifoldmcp-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/manifoldmcp-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/manifoldmcp-com/llms/manifoldmcp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/manifoldmcp-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/manifoldmcp-com/well-known/manifoldmcp-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/manifoldmcp-com-security.txt
- group: auth
  href: https://artifacts.apis.io/manifoldmcp-com/well-known/manifoldmcp-com-manifoldmcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/manifoldmcp-com-manifoldmcp-security.txt
- group: agent
  href: https://artifacts.apis.io/manifoldmcp-com/well-known/manifoldmcp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/manifoldmcp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/manifoldmcp-com/hosts/manifoldmcp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/manifoldmcp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/manifoldmcp-com/vendors/manifoldmcp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/manifoldmcp-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.manifoldmcp.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.manifoldmcp.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.manifoldmcp.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.manifoldmcp.com/sign-in
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/manifoldmcp
- group: docs
  title: ''
  type: Documentation
  url: https://www.manifoldmcp.com/docs
- group: company
  title: ''
  type: Blog
  url: https://www.manifoldmcp.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.manifoldmcp.com/docs/index
- group: auth
  href: https://artifacts.apis.io/manifoldmcp-com/security/manifoldmcp-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/manifoldmcp-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/manifoldmcp-com/security/manifoldmcp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/manifoldmcp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.manifoldmcp.com/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/manifoldmcp/marketing-skills
created: '2026-11-17'
description: Manifold is a London‑based company that provides a hosted Marketing Data Connector (MCP) server for AI agents. It offers live SEO rankings, keyword research, backlink analysis, social media posts, ad library data, and verified work‑email company lookups. Users get 250 free credits per month and can connect Claude, ChatGPT, Cursor, or other agents to query real‑time marketing data.
image: https://www.manifoldmcp.com/og.png?v=2
layout: provider
modified: '2026-11-17'
name: Manifold
nav: Providers
network: true
overview: 'Manifold is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Artificial Intelligence, Data, and SEO.


  Manifold''s developer surface includes authentication, pricing, documentation, engineering blog, getting-started guide, and 17 more developer resources.'
plans:
- name: Manifold Plans Pricing
  plan_count: 6
  slug: manifoldmcp-com-plans-pricing
random_paper: 6
score:
  band: thin
  composite: 31.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.41
      facet: regulatory
      mean: 15.1
      score: 24.5
      weight: 0.15
    base: 29.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.35
  coverage:
    artifact_dirs: 14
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
    developer_ergonomics: 41.2
    discoverability: 75.0
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 31.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/manifoldmcp-com/manifoldmcp-com-2026-12-08T225934.png
security:
- kind: authentication
  name: Manifold Authentication
  slug: manifoldmcp-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Manifold Domain Security
  slug: manifoldmcp-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Manifold Vulnerability Disclosure
  slug: manifoldmcp-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: manifoldmcp-com
tags:
- Company
- Marketing
- Artificial Intelligence
- Data
- SEO
website: https://www.manifoldmcp.com/
---
