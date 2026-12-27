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
- description: Payment Solutions and QuickPay for Carriers
  name: Payments API
  slug: payments-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/triumphpay/hosts/triumphpay-hosts.yml
  title: ''
  type: Hosts
  url: hosts/triumphpay-hosts.yml
- group: other
  href: https://artifacts.apis.io/triumphpay/vendors/triumphpay-vendors.yml
  title: ''
  type: Vendors
  url: vendors/triumphpay-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://triumph.io/terms-of-service/
- group: operate
  title: ''
  type: Support
  url: https://triumph.io/support/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.triumphpay.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://triumph.io/privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://triumphpay.com/login/
- group: other
  title: ''
  type: Leadership
  url: https://triumph.io/about-us/leadership/
- group: company
  title: ''
  type: Blog
  url: https://triumph.io/about-us/blog/
- group: auth
  href: https://artifacts.apis.io/triumphpay/security/triumphpay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/triumphpay-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://triumph.io/
coverage:
  checked: '2026-11-15'
  detail: The provider's public documentation pages are HTML only and contain no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL specifications.
  evidence:
  - status: 200
    url: https://triumph.io/carrier/payments/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: Triumph provides payment and financing solutions for trucking carriers, including same‑day funding, QuickPay, invoice factoring, ACH, check and wire options. It also offers equipment financing, insurance coverage, and a fuel card program through its Triumph Select Carrier Program. The services are delivered under the Triumph brand and its TBK Bank subsidiary.
image: https://triumph.io/api/opengraph-image?image_src=https%3A%2F%2Fstatic.triumph.io%2Fwp-content%2Fuploads%2F2025%2F05%2Fcarrier-payments-header-scaled.jpeg
layout: provider
modified: '2026-11-15'
name: Triumph Network
nav: Providers
network: true
overview: 'Triumph Network is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Factoring, Carrier Solutions, Equipment Financing, and Insurance.


  Triumph Network''s developer surface includes support, engineering blog, and 9 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 14.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.23
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Triumph Network Domain Security
  slug: triumphpay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: triumphpay
tags:
- Payments
- Factoring
- Carrier Solutions
- Equipment Financing
- Insurance
- Fuel Card
- TBK Bank
website: https://triumph.io/
---
