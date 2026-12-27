---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: operate
  href: https://artifacts.apis.io/hopgraph-com/rate-limits/hopgraph-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hopgraph-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hopgraph-com/plans/hopgraph-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hopgraph-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hopgraph-com/conventions/hopgraph-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hopgraph-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/hopgraph-com/authentication/hopgraph-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hopgraph-com-authentication.yml
- group: other
  href: https://artifacts.apis.io/hopgraph-com/hosts/hopgraph-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hopgraph-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/hopgraph-com/vendors/hopgraph-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hopgraph-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hopgraph.com/terms
- group: start
  title: ''
  type: SignUp
  url: https://hopgraph.com/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hopgraph.com/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://hopgraph.com/docs
- group: auth
  href: https://artifacts.apis.io/hopgraph-com/security/hopgraph-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hopgraph-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hopgraph.com/
coverage:
  checked: '2026-11-11'
  detail: Documentation pages are rendered via JavaScript, preventing machine-readable spec discovery.
  evidence:
  - status: 200
    url: https://hopgraph.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-11'
description: HopGraph provides a verification service that cross‑references eleven Australian and New Zealand government registers in a single query. It checks companies, directors and licences for bans, disqualifications, phoenix indicators and early warnings from the NZ Gazette, returning a timestamped record via an API or web interface. The service is aimed at accountants, lawyers and other professionals who need risk‑based customer due diligence across the two jurisdictions.
layout: provider
modified: '2026-11-11'
name: hopgraph-com
nav: Providers
network: true
overview: 'hopgraph-com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Business Verification, Compliance, Government Data, and Monitoring.


  hopgraph-com''s developer surface includes authentication, signup flow, getting-started guide, and 9 more developer resources.'
plans:
- name: hopgraph-com Plans Pricing
  plan_count: 3
  slug: hopgraph-com-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 5
  name: hopgraph-com Rate Limits
  slug: hopgraph-com-rate-limits
score:
  band: emerging
  composite: 22.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 13.3
      score: 14.1
      weight: 0.15
    base: 22.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.71
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 24.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 35.7
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hopgraph-com/hopgraph-com-2026-12-08T215027.png
security:
- kind: authentication
  name: hopgraph-com Authentication
  slug: hopgraph-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: hopgraph-com Domain Security
  slug: hopgraph-com-domain-security
  summary_line: TLSv1.3
slug: hopgraph-com
tags:
- Business Verification
- Compliance
- Government Data
- Monitoring
website: https://hopgraph.com/
---
