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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/getnashglobal-com/hosts/getnashglobal-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getnashglobal-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getnashglobal-com/vendors/getnashglobal-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getnashglobal-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/getnashglobal-com/security/getnashglobal-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getnashglobal-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getnashglobal.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nashglobal
- group: company
  title: ''
  type: Twitter
  url: https://x.com/getnashglobal
coverage:
  detail: The recorded domain getnashglobal.com (and www.) answers HTTP 302 to https://www.hugedomains.com/domain_profile.cfm?d=getnashglobal.com, a domain-marketplace for-sale page; the Website pointer is left as recorded per roadmap#1203. The Y Combinator profile still lists Nash as Active with that domain, so this records a lapsed company surface, not a verified shutdown. No replacement domain was found by search; no API, docs or developer surface could be reached.
  evidence:
  - status: 302
    url: https://getnashglobal.com/
  - status: 403
    url: https://www.hugedomains.com/domain_profile.cfm?d=getnashglobal.com
  - status: 200
    url: https://www.ycombinator.com/companies/nash-2
  - status: 200
    url: https://www.linkedin.com/company/nashglobal
  - status: 200
    url: https://x.com/getnashglobal
  reason: defunct
  state: none
created: '2026-12-16'
description: Nash (Y Combinator Winter 2022) describes itself as an all-in-one finance platform for borderless businesses in Africa. Its ledger-based operating system lets finance teams manage all their finance flows in one place, connecting money accounts, accounting systems, payment service providers, treasury operations and spend management, so businesses get finance tools without building costly in-house infrastructure. Founded by Anthony Wagacha and associated with Nairobi, Kenya. As of 2026-12-16 its recorded domain getnashglobal.com redirects to a HugeDomains for-sale listing, so no company-operated website or developer surface could be read.
layout: provider
modified: '2026-12-16'
name: Nash
nav: Providers
network: true
overview: Nash is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Finance Platform, Payments, and Treasury.
plans:
- name: Nash Plans Pricing
  plan_count: 0
  slug: getnashglobal-com-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: Nash Rate Limits
  slug: getnashglobal-com-rate-limits
score:
  band: minimal
  composite: 1.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.73
      facet: regulatory
      mean: 19.5
      score: 1.3
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.73
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 1.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 1.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nash Domain Security
  slug: getnashglobal-com-domain-security
  summary_line: TLSv1.3
slug: getnashglobal-com
tags:
- Company
- Fintech
- Finance Platform
- Payments
- Treasury
- Spend Management
- Africa
website: https://getnashglobal.com/
---
