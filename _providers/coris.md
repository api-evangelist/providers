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
    mcp_server: verified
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
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.coris.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.coris.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.coris.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.coris.ai/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.coris.ai
- group: auth
  title: ''
  type: TrustCenter
  url: https://app.vanta.com/coris.ai/trust/arsi94297t65innpfr1how
- group: build
  title: ''
  type: Integrations
  url: https://www.coris.ai/integrations
- group: start
  title: ''
  type: SignUp
  url: https://www.coris.ai/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.coris.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.coris.ai/privacy-policy
- group: auth
  href: https://artifacts.apis.io/coris/security/coris-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/coris-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/coris/security/coris-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coris-domain-security.yml
- group: design
  href: https://artifacts.apis.io/coris/lifecycle/coris-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/coris-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/coris/well-known/coris-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coris-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/coris/terms/coris-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coris-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coris/privacy/coris-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coris-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coris/compliance/coris-compliance.yml
  title: ''
  type: Attestations
  url: compliance/coris-compliance.yml
- group: other
  href: https://artifacts.apis.io/coris/eligibility/coris-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coris-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/coris/data-license/coris-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/coris-data-license.yml
created: '2026-07-17'
description: Coris is an AI platform for merchant and payment risk, providing modern risk infrastructure for vertical SaaS platforms, payment processors, ISOs, PayFacs, and sponsor banks. Its MerchantProfiler product returns 100+ structured data attributes on any business — pulled from Secretary of State records, online presence, customer reviews, website/content signals, adverse media, and operational data — to power faster, more accurate merchant onboarding, KYB, underwriting, and ongoing risk monitoring. The platform also spans transaction monitoring, AI risk agents, and managed risk workflows, exposed through both a no-code console and REST APIs so customers can automate the full merchant lifecycle. Founded in 2022 and based in Palo Alto, Coris is backed by Lux Capital, Exponent Founders Capital, and Y Combinator, and works with companies including GoFundMe, Kajabi, Clio, and Cherry. Developer documentation is published on a password-gated ReadMe portal; this profile was enriched from
  public surfaces (marketing site, status page, trust center, legal pages).
image: https://files.readme.io/3f05149-small-Coris_Logo_vF_w_With_padding.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.coris.ai over HTTP.
  name: Coris MCP Server
  slug: coris
modified: '2026-07-18'
name: Coris
nav: Providers
network: true
overview: 'Coris is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Risk Management, Fraud Prevention, and Payments.


  Coris'' developer surface includes documentation, engineering blog, signup flow, and 16 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 19.5
      score: 9.2
      weight: 0.15
    base: 20.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.95
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 58.3
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 19.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/coris/coris-2026-07-25T210451.png
security:
- kind: domain-security
  name: Coris Domain Security
  slug: coris-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Coris Trust Center
  slug: coris-trust-center
  summary_line: trust center published
slug: coris
tags:
- Company
- Fintech
- Risk Management
- Fraud Prevention
- Payments
- Merchant Onboarding
- KYB
- Underwriting
- Artificial Intelligence
website: https://www.coris.ai/
---
