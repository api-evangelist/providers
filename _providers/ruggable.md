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
artifact_total: 1
common:
- group: design
  href: https://artifacts.apis.io/ruggable/conformance/ruggable-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ruggable-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ruggable/well-known/ruggable-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ruggable-well-known.yml
- group: other
  href: https://artifacts.apis.io/ruggable/hosts/ruggable-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ruggable-hosts.yml
- group: other
  href: https://artifacts.apis.io/ruggable/vendors/ruggable-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ruggable-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ruggable.com/pages/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://ruggable.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ruggable.com/pages/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://ruggable.com/account/login
- group: auth
  href: https://artifacts.apis.io/ruggable/security/ruggable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ruggable-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ruggable.com
coverage:
  checked: '2026-12-17'
  detail: Ruggable provides only a consumer e‑commerce site with no public developer API.
  evidence:
  - status: 200
    url: https://ruggable.com
  reason: tenant-only
  state: none
created: '2026-12-17'
description: Ruggable designs and sells washable, interchangeable rugs that combine style with practicality. Customers can choose from a wide range of designs, purchase a rug and its matching washable cover, and clean the cover in a standard home washing machine. The company emphasizes easy maintenance, sustainability through reusable products, and a seamless online shopping experience, offering free shipping and returns within the United States.
image: https://cdn.shopify.com/s/files/1/1033/0751/files/LinkSharing-SEO-Thumbnail_112526_a0d4c499-a24a-4280-8169-e7a99bf156d8.jpg?v=1795658074
layout: provider
modified: '2026-12-17'
name: Ruggable
nav: Providers
network: true
overview: 'Ruggable is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Home Decor, Washable Rugs, and Sustainable.


  Ruggable''s developer surface includes support and 9 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 13.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.35
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.4
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ruggable Domain Security
  slug: ruggable-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ruggable
tags:
- Company
- E-Commerce
- Home Decor
- Washable Rugs
- Sustainable
website: https://ruggable.com
---
