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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/ccavenue/plans/ccavenue-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ccavenue-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.ccavenue.com/
- group: design
  href: https://artifacts.apis.io/ccavenue/conformance/ccavenue-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ccavenue-conformance.yml
- group: other
  href: https://artifacts.apis.io/ccavenue/hosts/ccavenue-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ccavenue-hosts.yml
- group: other
  href: https://artifacts.apis.io/ccavenue/vendors/ccavenue-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ccavenue-vendors.yml
- group: build
  href: https://artifacts.apis.io/ccavenue/packages/ccavenue-packages.yml
  title: ''
  type: SDKs
  url: packages/ccavenue-packages.yml
- group: build
  href: https://artifacts.apis.io/ccavenue/packages/ccavenue-packages.yml
  title: ''
  type: Packages
  url: packages/ccavenue-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ccavenue.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ccavenue.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ccavenue.com/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.ccavenue.com/whats-new
- group: company
  title: ''
  type: Blog
  url: https://www.ccavenue.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ccavenue.com/merchant-onboarding-requisites
- group: auth
  href: https://artifacts.apis.io/ccavenue/security/ccavenue-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ccavenue-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ccavenue/security/ccavenue-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ccavenue-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ccavenue.com/
coverage:
  checked: '2026-11-17'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's hosts after probing known spec endpoints.
  evidence:
  - status: 404
    url: https://api.ccavenue.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: CCAvenue provides digital payment solutions and platforms in India, offering services such as payment gateway, invoice payments, subscriptions, storefront, token pay, and commerce AI. It serves merchants across various sectors, enabling online transactions, recurring billing, and integrated payment experiences. The company emphasizes security, compliance, and a range of payment options for businesses of all sizes.
layout: provider
modified: '2026-11-16'
name: CCAvenue
nav: Providers
network: true
overview: 'CCAvenue is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Fintech, India, and E-Commerce.


  CCAvenue''s developer surface includes pricing, changelog, engineering blog, getting-started guide, and 12 more developer resources.'
plans:
- name: CCAvenue Plans Pricing
  plan_count: 2
  slug: ccavenue-plans-pricing
random_paper: 2
score:
  band: emerging
  composite: 21.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.33
      facet: regulatory
      mean: 19.5
      score: 17.3
      weight: 0.15
    base: 22.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.71
  coverage:
    artifact_dirs: 12
    catalog_earned: 33.0
    catalog_earned_first_party: 8.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 44.6
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 21.7
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CCAvenue Domain Security
  slug: ccavenue-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: CCAvenue Trust Center
  slug: ccavenue-trust-center
  summary_line: PCI DSS
slug: ccavenue
tags:
- Company
- Payments
- Fintech
- India
- E-Commerce
website: https://ccavenue.com/
---
