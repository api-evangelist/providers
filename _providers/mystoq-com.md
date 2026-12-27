---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: flavored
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
  score: 1.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for Mystoq e‑commerce platform
  name: Mystoq API
  slug: mystoq-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://www.tkawen.com/security
- group: other
  href: https://artifacts.apis.io/mystoq-com/a2a/mystoq-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/mystoq-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/mystoq-com/llms/mystoq-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mystoq-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/mystoq-com/well-known/mystoq-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mystoq-com-security.txt
- group: agent
  href: https://artifacts.apis.io/mystoq-com/well-known/mystoq-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mystoq-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mystoq-com/hosts/mystoq-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mystoq-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mystoq-com/vendors/mystoq-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mystoq-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mystoq.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mystoq.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://mystoq.com/press/
- group: start
  title: ''
  type: Login
  url: https://mystoq.com/dashboard/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mystoq.com/developers
- group: company
  title: ''
  type: Blog
  url: https://mystoq.com/blog/
- group: auth
  href: https://artifacts.apis.io/mystoq-com/security/mystoq-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mystoq-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mystoq-com/security/mystoq-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mystoq-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mystoq.com/
coverage:
  checked: '2026-11-19'
  detail: Developer portal provides documentation but no OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://mystoq.com/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: Mystoq is an Algerian startup offering a cash‑on‑delivery e‑commerce platform that enables merchants to quickly launch online stores. The service handles local shipping across 69 provinces, provides fraud protection with FakeShield, and manages payments so sellers only receive funds after a sale is completed. Backed by TKAWEN and officially registered with a D‑U‑N‑S number, Mystoq aims to simplify digital retail for businesses in Algeria.
image: https://mystoq.com/og-mystoq-en.png
layout: provider
modified: '2026-11-18'
name: Mystoq
nav: Providers
network: true
overview: 'Mystoq is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include E-Commerce, Algeria, Startups, Cash on Delivery, and Fintech.


  Mystoq''s developer surface includes engineering blog and 15 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 15.1
      score: 23.0
      weight: 0.15
    base: 15.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.72
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 76.8
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - algeria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
    - mena
    - north-africa
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mystoq Domain Security
  slug: mystoq-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Mystoq Vulnerability Disclosure
  slug: mystoq-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: mystoq-com
tags:
- E-Commerce
- Algeria
- Startups
- Cash on Delivery
- Fintech
website: https://mystoq.com/
---
