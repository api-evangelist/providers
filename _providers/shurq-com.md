---
access_model:
  confidence: medium
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/shurq-com/plans/shurq-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shurq-com-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://shurq.com/security
- group: auth
  href: https://artifacts.apis.io/shurq-com/authentication/shurq-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shurq-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/shurq-com/conformance/shurq-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shurq-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/shurq-com/llms/shurq-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shurq-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/shurq-com/well-known/shurq-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shurq-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/shurq-com/hosts/shurq-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shurq-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/shurq-com/vendors/shurq-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shurq-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://shurq.com/security
- group: start
  title: ''
  type: Login
  url: https://shurq.com/auth/sign-in
- group: start
  title: ''
  type: GettingStarted
  url: https://shurq.com/docs/mcp
- group: auth
  href: https://artifacts.apis.io/shurq-com/security/shurq-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/shurq-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/shurq-com/security/shurq-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shurq-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shurq.com/
- group: docs
  title: ''
  type: Documentation
  url: https://shurq.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://shurq.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://shurq.com/news
- group: operate
  title: ''
  type: Support
  url: https://shurq.com/help-center
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shurq.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shurq.com/privacy-policy
- group: operate
  title: ''
  type: Roadmap
  url: https://shurq.com/roadmap
coverage:
  checked: '2026-11-24'
  detail: Documentation page provides HTML only and no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL files were found.
  evidence:
  - status: 200
    url: https://shurq.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Shurq is an Amazon seller analytics and AI automation platform that provides profit‑first PPC bidding, inventory monitoring, rank protection, and real‑time profit reporting. Built by Amazon sellers for sellers, it offers tools such as AI‑driven ad management, search intelligence, and stream analytics, all designed to maximize profitability while minimizing wasted ad spend. Based in London, Shurq emphasizes transparency, simplicity, and data‑driven decision making for brands, agencies, and individual sellers.
image: https://shurq.com/api/og?title=Shurq+%E2%80%94+Amazon+Seller+Analytics+%26+AI+Automation+Platform&subtitle=Hourly+analytics%2C+AI-powered+advertising%2C+and+keyword+intelligence+for+Amazon+sellers.&type=home&brand=v2.1
layout: provider
modified: '2026-11-24'
name: Shurq
nav: Providers
network: true
overview: 'Shurq is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Amazon, Analytics, Artificial Intelligence, and Advertising.


  Shurq''s developer surface includes authentication, getting-started guide, documentation, pricing, engineering blog, support, and 15 more developer resources.'
plans:
- name: Shurq Plans Pricing
  plan_count: 2
  slug: shurq-com-plans-pricing
random_paper: 7
score:
  band: thin
  composite: 32.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.09
      facet: regulatory
      mean: 15.1
      score: 29.0
      weight: 0.15
    base: 30.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.77
  coverage:
    artifact_dirs: 14
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 55.4
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.8
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Shurq Authentication
  slug: shurq-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Shurq Domain Security
  slug: shurq-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Shurq Trust Center
  slug: shurq-com-trust-center
  summary_line: SOC 2, GDPR
slug: shurq-com
tags:
- Company
- Amazon
- Analytics
- Artificial Intelligence
- Advertising
website: https://shurq.com/
---
