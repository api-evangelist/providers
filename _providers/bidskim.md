---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    mcp_server: verified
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: BidSkim offers a read‑only API for accessing public tender data; documentation is at the MCP page.
  name: BidSkim API
  slug: bidskim-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/bidskim/mcp/bidskim-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/bidskim-hosted-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/bidskim/plans/bidskim-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bidskim-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/bidskim/llms/bidskim-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bidskim-llms.txt
- group: other
  href: https://artifacts.apis.io/bidskim/hosts/bidskim-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bidskim-hosts.yml
- group: other
  href: https://artifacts.apis.io/bidskim/vendors/bidskim-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bidskim-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://bidskim.com/market/security
- group: docs
  title: ''
  type: Documentation
  url: https://bidskim.com/guides
- group: auth
  href: https://artifacts.apis.io/bidskim/security/bidskim-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bidskim-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bidskim.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://bidskim.com/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://bidskim.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bidskim.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bidskim.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://bidskim.com/support
- group: start
  title: ''
  type: SignUp
  url: https://bidskim.com/signup
- group: commercial
  href: https://artifacts.apis.io/bidskim/terms/bidskim-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bidskim-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bidskim/privacy/bidskim-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bidskim-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bidskim/eligibility/bidskim-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bidskim-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bidskim/ai-preferences/bidskim-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bidskim-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bidskim/data-license/bidskim-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bidskim-data-license.yml
coverage:
  checked: '2026-10-30'
  detail: BidSkim provides a public MCP page but no OpenAPI, GraphQL, AsyncAPI, or other machine‑readable contract is published.
  evidence:
  - status: 200
    url: https://bidskim.com/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-30'
description: BidSkim provides AI-powered tender match reports for small suppliers in Britain, delivering daily email alerts of public-sector contracts that fit the supplier's services, region, contract size and certifications. It reads over 600 buyer sites each morning, covering 800,000+ notices, 10,000+ buyers, and helps users win public contracts by surfacing relevant opportunities early, saving time and increasing win rates.
image: https://bidskim.com/source-logos/find-a-tender-logo.png
layout: provider
modified: '2026-10-30'
name: BidSkim
nav: Providers
network: true
overview: 'BidSkim is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Procurement, Public Sector, Tenders, United Kingdom, and Construction.


  BidSkim''s developer surface includes documentation, pricing, support, signup flow, and 16 more developer resources.'
plans:
- name: BidSkim Plans Pricing
  plan_count: 3
  slug: bidskim-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: BidSkim Rate Limits
  slug: bidskim-rate-limits
score:
  band: thin
  composite: 27.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.03
      facet: regulatory
      mean: 13.3
      score: 13.1
      weight: 0.15
    base: 27.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.86
  coverage:
    artifact_dirs: 26
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 66.7
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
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
  previous_composite: 27.9
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bidskim/bidskim-2026-11-03T121704.png
security:
- kind: authentication
  name: BidSkim Authentication
  slug: bidskim-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: BidSkim Domain Security
  slug: bidskim-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bidskim
tags:
- Procurement
- Public Sector
- Tenders
- United Kingdom
- Construction
- Artificial Intelligence
website: https://bidskim.com
---
