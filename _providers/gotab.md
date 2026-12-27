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
api_count: 1
apis:
- description: API documentation for GoTab's integrated entertainment commerce platform, covering POS, QR ordering, loyalty, and more.
  name: GoTab API
  slug: gotab-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/gotab/plans/gotab-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gotab-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gotab/conformance/gotab-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gotab-conformance.yml
- group: other
  href: https://artifacts.apis.io/gotab/hosts/gotab-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gotab-hosts.yml
- group: other
  href: https://artifacts.apis.io/gotab/vendors/gotab-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gotab-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gotab.com/terms-of-use
- group: auth
  title: ''
  type: Security
  url: https://gotab.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gotab.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://gotab.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://gotab.com/media
- group: docs
  title: ''
  type: Documentation
  url: https://gotab.com/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://gotab.com/es/latest/gotab-launches-reseller-certification-program-to-enhance-personalized-support-onboarding-for-operators-with-trusted-partner-network
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.gotab.io/operator/
- group: auth
  href: https://artifacts.apis.io/gotab/security/gotab-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gotab-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gotab.com
coverage:
  checked: '2026-12-02'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://gotab.com/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: GoTab provides an integrated entertainment commerce platform delivering point‑of‑sale, QR ordering, kitchen display, self‑ordering kiosks, loyalty, gift‑cards, and subscription management for venues such as bars, restaurants, breweries, hotels, and event spaces. Their cloud‑based solution supports Android, iOS and Windows devices, offers offline capabilities, and includes analytics and guest engagement tools to help businesses increase efficiency and revenue.
image: https://cdn.prod.website-files.com/63d0c7d22bb75d6179e260fe/673e412c31c563b8d3480579_hardware.avif
layout: provider
modified: '2026-12-02'
name: GoTab
nav: Providers
network: true
overview: 'GoTab is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Point-of-Sale, Hospitality, QR Ordering, and Loyalty.


  GoTab''s developer surface includes pricing, documentation, getting-started guide, and 11 more developer resources.'
plans:
- name: GoTab Plans Pricing
  plan_count: 3
  slug: gotab-plans-pricing
random_paper: 5
score:
  band: emerging
  composite: 26.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 25.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.27
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 58.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.3
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gotab/gotab-2026-12-08T212946.png
security:
- kind: domain-security
  name: GoTab Domain Security
  slug: gotab-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gotab
tags:
- Company
- Point-of-Sale
- Hospitality
- QR Ordering
- Loyalty
website: https://gotab.com
---
