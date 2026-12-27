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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation is available but no machine‑readable contract was found.
  name: Quincus API
  slug: quincus-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/quincus/llms/quincus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quincus-llms.txt
- group: agent
  href: https://artifacts.apis.io/quincus/well-known/quincus-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/quincus-well-known.yml
- group: other
  href: https://artifacts.apis.io/quincus/hosts/quincus-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/quincus-hosts.yml
- group: other
  href: https://artifacts.apis.io/quincus/vendors/quincus-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/quincus-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://quincus.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://quincus.com/newsroom
- group: auth
  href: https://artifacts.apis.io/quincus/security/quincus-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/quincus-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/quincus/security/quincus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quincus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://quincus.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.quincus.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.quincus.com
- group: company
  title: ''
  type: Blog
  url: https://quincus.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://quincus.com/platform/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://quincus.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://quincus.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://quincus.com/contact
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://quincus.com/mcp
  - status: 200
    url: https://quincus.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: partner-login
  state: gated
created: '2026-12-20'
description: Quincus builds an optimization and simulation core that plans routes, prices capacity, and models disruption for ports, air cargo, freight, and healthcare supply chains. Their platform products enable routing, pricing, costing, simulation, estimation, and network design across sovereign networks and various sectors. With over a decade of continuous production, Quincus serves multinational operators, offering a patented engine to improve logistics efficiency and resilience.
image: https://quincus.com/og-image.png
layout: provider
modified: '2026-12-20'
name: Quincus
nav: Providers
network: true
overview: 'Quincus is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Logistics, Optimization, Simulation, and Supply Chain.


  Quincus'' developer surface includes documentation, engineering blog, pricing, support, and 12 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 19.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 18.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.09
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Quincus Domain Security
  slug: quincus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Quincus Vulnerability Disclosure
  slug: quincus-vulnerability-disclosure
  summary_line: no policy recorded
slug: quincus
tags:
- Company
- Logistics
- Optimization
- Simulation
- Supply Chain
- Software-as-a-Service
website: https://quincus.com/
---
