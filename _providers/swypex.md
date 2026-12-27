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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.swypex.com/feed.xml
- group: company
  title: ''
  type: Website
  url: https://www.swypex.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.swypex.com/
- group: operate
  title: ''
  type: Support
  url: https://support.swypex.com/
- group: start
  title: ''
  type: SignUp
  url: https://app.swypex.com/en/onboarding/phone
- group: commercial
  title: ''
  type: TermsOfService
  url: https://support.swypex.com/en/articles/8024194-terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://support.swypex.com/en/articles/8024204-privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Swypex
- group: agent
  href: https://artifacts.apis.io/swypex/well-known/swypex-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/swypex-well-known.yml
- group: auth
  href: https://artifacts.apis.io/swypex/well-known/swypex-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/swypex-security.txt
- group: auth
  href: https://artifacts.apis.io/swypex/security/swypex-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/swypex-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.swypex.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/swypex/security/swypex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swypex-domain-security.yml
- group: design
  href: https://artifacts.apis.io/swypex/conformance/swypex-conformance.yml
  title: ''
  type: Conformance
  url: conformance/swypex-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://support.swypex.com/en/articles/8024204-privacy-policy
created: '2026-07-17'
description: Swypex is an Egyptian fintech, founded in 2022 and headquartered at Smart Village in Cairo, that provides an all-in-one financial management platform for businesses. The platform bundles corporate cards, payments, invoice management, and working capital financing into one system, giving finance teams real-time visibility and control over company spend. Swypex launched Egypt's first approval-based corporate card, where each transaction's limit unlocks only after real-time review and approval by the company's finance team, and offers e-invoicing (with an Odoo integration) and Swypextend working-capital financing. Swypex is licensed by the Central Bank of Egypt and operates its card program in partnership with Visa and Mashreq Bank. It raised a $4M seed round led by Accel (Accel's first fintech investment in MENA), with Foundation Ventures and Raba Partnership. Swypex does not publish a public developer API; its products are delivered through web and mobile apps plus a small set
  of native integrations (Odoo, e-invoicing, Just2Pay).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/swypex.png
layout: provider
modified: '2026-10-06'
name: Swypex
nav: Providers
network: true
overview: 'Swypex is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Financial Services, Corporate Cards, and Spend Management.


  Swypex''s developer surface includes support, signup flow, and 13 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 19.5
      score: 26.3
      weight: 0.15
    base: 11.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.32
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - egypt
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
    - mena
    - north-africa
  previous_composite: 12.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/swypex/swypex-2026-09-02T161429.png
security:
- kind: domain-security
  name: Swypex Domain Security
  slug: swypex-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Swypex Vulnerability Disclosure
  slug: swypex-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: swypex
tags:
- Company
- Fintech
- Financial Services
- Corporate Cards
- Spend Management
- Payments
- Invoicing
- Working Capital
- Egypt
- MENA
website: https://www.swypex.com/
---
