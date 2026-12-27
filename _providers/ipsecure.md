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
api_count: 1
apis:
- description: IPSecure provides brand protection services for Amazon and Walmart sellers, helping them detect and takedown counterfeit listings, monitor intellectual property violations, and enforce marketplace pol
  name: IPSecure API
  slug: ipsecure-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/ipsecure/hosts/ipsecure-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ipsecure-hosts.yml
- group: other
  href: https://artifacts.apis.io/ipsecure/vendors/ipsecure-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ipsecure-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ipsecure.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://www.ipsecure.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ipsecure.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ipsecure.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/ipsecure/security/ipsecure-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ipsecure-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ipsecure.com
coverage:
  checked: '2026-12-04'
  detail: The API documentation returns HTML shells for OpenAPI endpoints, providing no machine‑readable spec.
  evidence:
  - status: 200
    url: https://app.ipsecure.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-04'
description: IPSecure provides brand protection services for Amazon and Walmart sellers, helping them detect and takedown counterfeit listings, monitor intellectual property violations, and enforce marketplace policies. The platform offers automated monitoring, alerts, and remediation workflows to safeguard brand integrity across major e‑commerce marketplaces. It integrates with retailer APIs and provides dashboards for compliance teams.
image: https://www.ipsecure.com/assets/homepage-social-preview.png
layout: provider
modified: '2026-12-04'
name: IPSecure
nav: Providers
network: true
overview: 'IPSecure is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Brand Protection, E-Commerce, Marketplace, Anti Counterfeit, and Security.


  IPSecure''s developer surface includes support and 7 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 11.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.92
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 57.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ipsecure/ipsecure-2026-12-08T221235.png
security:
- kind: domain-security
  name: IPSecure Domain Security
  slug: ipsecure-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ipsecure
tags:
- Brand Protection
- E-Commerce
- Marketplace
- Anti Counterfeit
- Security
website: https://www.ipsecure.com
---
