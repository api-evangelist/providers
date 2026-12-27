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
- group: other
  href: https://artifacts.apis.io/domainroc-com/hosts/domainroc-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/domainroc-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/domainroc-com/vendors/domainroc-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/domainroc-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.domainroc.com/zh/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.domainroc.com/zh/terms
- group: operate
  title: ''
  type: Support
  url: https://www.domainroc.com/zh/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.domainroc.com/zh/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.domainroc.com/zh/pricing
- group: start
  title: ''
  type: Login
  url: https://www.domainroc.com/zh/login
- group: company
  title: ''
  type: Blog
  url: https://www.domainroc.com/zh/blog
- group: auth
  href: https://artifacts.apis.io/domainroc-com/security/domainroc-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/domainroc-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://domainroc.com/
coverage:
  checked: '2026-11-05'
  detail: Provider's website offers documentation pages but no machine‑readable OpenAPI, AsyncAPI, GraphQL or other contract was found.
  evidence:
  - status: 200
    url: https://www.domainroc.com/zh
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-05'
description: 'domainroc-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://www.domainroc.com/images/domainroc-social-v1.png
layout: provider
modified: '2026-11-05'
name: DomainROC
nav: Providers
network: true
overview: 'DomainROC is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Domain, Registration, Cryptocurrency, Hosting, and VPS.


  DomainROC''s developer surface includes support, pricing, engineering blog, and 8 more developer resources.'
plans:
- name: DomainROC Plans Pricing
  plan_count: 0
  slug: domainroc-com-plans-pricing
random_paper: 0
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 13.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.55
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 39.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: DomainROC Domain Security
  slug: domainroc-com-domain-security
  summary_line: TLSv1.3
slug: domainroc-com
tags:
- Domain
- Registration
- Cryptocurrency
- Hosting
- VPS
website: https://domainroc.com/
---
