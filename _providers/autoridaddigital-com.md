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
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/autoridaddigital-com/plans/autoridaddigital-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/autoridaddigital-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/autoridaddigital-com/security/autoridaddigital-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/autoridaddigital-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/autoridaddigital-com/llms/autoridaddigital-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/autoridaddigital-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/autoridaddigital-com/mcp/autoridaddigital-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/autoridaddigital-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/autoridaddigital-com/well-known/autoridaddigital-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/autoridaddigital-com-security.txt
- group: auth
  href: https://artifacts.apis.io/autoridaddigital-com/well-known/autoridaddigital-com-autoridaddigital-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/autoridaddigital-com-autoridaddigital-security.txt
- group: agent
  href: https://artifacts.apis.io/autoridaddigital-com/well-known/autoridaddigital-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/autoridaddigital-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/autoridaddigital-com/hosts/autoridaddigital-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/autoridaddigital-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/autoridaddigital-com/vendors/autoridaddigital-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/autoridaddigital-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.autoridaddigital.com/en/privacy
- group: auth
  href: https://artifacts.apis.io/autoridaddigital-com/security/autoridaddigital-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/autoridaddigital-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/autoridaddigital-com/security/autoridaddigital-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autoridaddigital-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://autoridaddigital.com/
- group: company
  title: ''
  type: Blog
  url: https://www.autoridaddigital.com/blog
- group: other
  href: https://artifacts.apis.io/autoridaddigital-com/privacy/autoridaddigital-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/autoridaddigital-com-privacy-policy.yml
coverage:
  checked: '2026-11-02'
  detail: Autoridad Digital provides SEO and digital marketing services and does not expose a public API.
  evidence:
  - status: 200
    url: https://www.autoridaddigital.com/
  reason: not-a-software-company
  state: none
created: '2026-11-02'
description: Autoridad Digital es una agencia especializada en SEO avanzado, GEO (Generative Engine Optimization) y construcción de autoridad digital para dominar nichos. Fundada por Federico Noya y operada por TONYBERIA SL en Fuengirola, España, ofrece servicios de SEO, GEO, Answer Engine Optimization, Topical Authority, Authority Stacking y Digital PR, atendiendo a clientes en España y América Latina.
image: https://www.autoridaddigital.com/autoridad-digital-logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.autoridaddigital.com.
  name: Autoridad Digital MCP Server
  slug: autoridaddigital-com-mcp-yml
modified: '2026-11-02'
name: Autoridad Digital
nav: Providers
network: true
overview: 'Autoridad Digital is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include SEO, Digital Marketing, Geo, Spain, and Agency.


  Autoridad Digital''s developer surface includes engineering blog and 14 more developer resources.'
plans:
- name: Autoridad Digital Plans Pricing
  plan_count: 4
  slug: autoridaddigital-com-plans-pricing
random_paper: 15
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    base: 16.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.47
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 68.3
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/autoridaddigital-com/autoridaddigital-com-2026-12-08T193421.png
security:
- kind: domain-security
  name: Autoridad Digital Domain Security
  slug: autoridaddigital-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Autoridad Digital Vulnerability Disclosure
  slug: autoridaddigital-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: autoridaddigital-com
tags:
- SEO
- Digital Marketing
- Geo
- Spain
- Agency
website: https://autoridaddigital.com/
---
