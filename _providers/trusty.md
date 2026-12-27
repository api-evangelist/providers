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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/trusty/plans/trusty-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trusty-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/trusty/hosts/trusty-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trusty-hosts.yml
- group: other
  href: https://artifacts.apis.io/trusty/vendors/trusty-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/trusty-vendors.yml
- group: auth
  href: https://artifacts.apis.io/trusty/security/trusty-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trusty-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trustyhomes.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://trustyhomes.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://trustyhomes.com/signup
- group: start
  title: ''
  type: Login
  url: https://trustyhomes.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trustyhomes.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trustyhomes.com/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://trustyhomes.com/privacy-policy
coverage:
  checked: '2026-12-24'
  detail: trustyhomes.com is a login-gated web product for DRE-licensed agents whose sitemap lists only pricing, login, signup, privacy and terms; /developers, /api and /llms.txt return 404, and api.trustyhomes.com does not answer, with no docs host, contract, SDK or MCP server published.
  evidence:
  - status: 200
    url: https://trustyhomes.com/
  - status: 404
    url: https://trustyhomes.com/developers
  - status: 404
    url: https://trustyhomes.com/api
  - status: 404
    url: https://trustyhomes.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: 'Trusty (Trusty Labs, Inc., California DRE #01527508, Y Combinator-backed) runs an agent-to-agent real estate network that privately matches qualified buyers with homeowners open to selling, giving licensed agents access to unlisted, off-market inventory. Agents manage past-client homeowner relationships and selling preferences, and use natural-language, AI-scored search to match buyer needs against the network. Access requires a valid DRE license. Trusty publishes no public developer API.'
image: https://static.trustyhomes.com/images/icon-192x192.png
layout: provider
modified: '2026-12-24'
name: Trusty
nav: Providers
network: true
overview: 'Trusty is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Off-Market Listings, Real Estate Agents, and Property Matching.


  Trusty''s developer surface includes pricing, signup flow, and 9 more developer resources.'
plans:
- name: Trusty Plans Pricing
  plan_count: 3
  slug: trusty-plans-pricing
random_paper: 19
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 17.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.76
  coverage:
    artifact_dirs: 7
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Trusty Domain Security
  slug: trusty-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trusty
tags:
- Company
- Real Estate
- Off-Market Listings
- Real Estate Agents
- Property Matching
- Artificial Intelligence
website: https://trustyhomes.com/
---
