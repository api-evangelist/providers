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
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.photonpay.com/security
- group: agent
  href: https://artifacts.apis.io/photonpay/llms/photonpay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/photonpay-llms.txt
- group: other
  href: https://artifacts.apis.io/photonpay/hosts/photonpay-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/photonpay-hosts.yml
- group: build
  href: https://artifacts.apis.io/photonpay/packages/photonpay-packages.yml
  title: ''
  type: SDKs
  url: packages/photonpay-packages.yml
- group: build
  href: https://artifacts.apis.io/photonpay/packages/photonpay-packages.yml
  title: ''
  type: Packages
  url: packages/photonpay-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.photonpay.com/agreement/terms-of-use
- group: start
  title: ''
  type: SignUp
  url: https://www.photonpay.com/cn-hk/blog/article/register-etsy
- group: auth
  title: ''
  type: Security
  url: https://www.photonpay.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.photonpay.com/agreement/privacy-and-cookie-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.photonpay.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.photonpay.com/cn-hk/news
- group: company
  title: ''
  type: Blog
  url: https://www.photonpay.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://api-doc.photonpay.com/
- group: auth
  href: https://artifacts.apis.io/photonpay/security/photonpay-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/photonpay-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/photonpay/security/photonpay-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/photonpay-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/photonpay/security/photonpay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/photonpay-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.photonpay.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.photonpay.com
  reason: no-developer-program
  state: none
created: '2026-12-18'
description: PhotonPay provides a stablecoin‑centric financial operating system that enables businesses to create, manage and move fiat and stablecoin assets globally. Its platform offers multi‑currency accounts, programmable payouts, card issuing, wallet services, and a suite of APIs for payments, conversions, and compliance, targeting enterprises, agencies, and fintech partners.
layout: provider
modified: '2026-12-18'
name: PhotonPay
nav: Providers
network: true
overview: 'PhotonPay is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Stablecoins, Embedded Finance, B2B Payments, and E-Commerce.


  PhotonPay''s developer surface includes signup flow, pricing, engineering blog, documentation, and 13 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.55
      facet: regulatory
      mean: 19.5
      score: 23.2
      weight: 0.15
    base: 20.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.65
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 53.6
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 23.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PhotonPay Domain Security
  slug: photonpay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PhotonPay Vulnerability Disclosure
  slug: photonpay-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: PhotonPay Trust Center
  slug: photonpay-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS
slug: photonpay
tags:
- Payments
- Stablecoins
- Embedded Finance
- B2B Payments
- E-Commerce
- Payroll
- Travel
website: https://www.photonpay.com
---
