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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/wingman-law/hosts/wingman-law-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wingman-law-hosts.yml
- group: other
  href: https://artifacts.apis.io/wingman-law/vendors/wingman-law-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/wingman-law-vendors.yml
- group: auth
  href: https://artifacts.apis.io/wingman-law/security/wingman-law-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wingman-law-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wingmanlaw.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wingmanlaw.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wingmanlaw.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://www.wingmanlaw.com/contact
- group: company
  title: ''
  type: Careers
  url: https://www.wingmanlaw.com/careers
coverage:
  checked: '2026-12-24'
  detail: wingmanlaw.com is a personal injury law firm site (case-review form, accident guides, team and careers pages) with no developer docs, llms.txt (404) or API host (api.wingmanlaw.com does not resolve); robots.txt disallows only its own site /api/ route.
  evidence:
  - status: 200
    url: https://www.wingmanlaw.com
  - status: 404
    url: https://www.wingmanlaw.com/llms.txt
  - status: 200
    url: https://www.wingmanlaw.com/robots.txt
  - status: 404
    url: https://www.wingmanlaw.com/.well-known/security.txt
  reason: not-a-software-company
  state: none
created: '2026-12-24'
description: Wingman Law (Wingman Law, P.C.) is a Y Combinator-backed personal injury law firm based in San Francisco, California, representing injured Californians across the Bay Area in car, truck, motorcycle, rideshare, pedestrian, bicycle, dog-bite, slip-and-fall and wrongful-death claims on a contingency basis. Its in-house engineering team, Wingman Labs, builds internal systems over claim data, policy language and insurer behavior to support its attorneys. The firm publishes consumer legal guides but no public API, developer program or machine-readable contract.
image: https://www.wingmanlaw.com/wingman-law-share-white-on-black.png
layout: provider
modified: '2026-12-24'
name: Wingman Law
nav: Providers
network: true
overview: 'Wingman Law is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal, Law Firms, Personal Injury, and Insurance Claims.


  Wingman Law''s developer surface includes support and 7 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 16.6
      score: 9.7
      weight: 0.15
    base: 9.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.13
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Wingman Law Domain Security
  slug: wingman-law-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wingman-law
tags:
- Company
- Legal
- Law Firms
- Personal Injury
- Insurance Claims
- Legal Tech
- California
website: https://www.wingmanlaw.com
---
