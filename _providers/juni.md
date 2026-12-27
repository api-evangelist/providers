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
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://www.juni.co/press
- group: auth
  href: https://artifacts.apis.io/juni/security/juni-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/juni-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/juni/security/juni-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/juni-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.juni.co/
- group: operate
  title: ''
  type: Support
  url: https://help.juni.co/en/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.juni.co/price-plans
- group: start
  title: ''
  type: SignUp
  url: https://app.juni.co/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.juni.co/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.juni.co/legal/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.juni.co/
- group: design
  href: https://artifacts.apis.io/juni/lifecycle/juni-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/juni-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/juni/conformance/juni-conformance.yml
  title: ''
  type: Conformance
  url: conformance/juni-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.juni.co/security
- group: agent
  href: https://artifacts.apis.io/juni/llms/juni-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/juni-llms.txt
- group: other
  href: https://artifacts.apis.io/juni/privacy/juni-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/juni-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/juni/compliance/juni-compliance.yml
  title: ''
  type: Attestations
  url: compliance/juni-compliance.yml
created: '2026-07-17'
description: 'Juni is a Swedish fintech (headquartered in Göteborg, founded 2020) that provides a financial platform for ecommerce and digital businesses: business banking with multi-currency accounts, corporate and virtual cards, local and global payments, spend management, working-capital financing, and AI-driven accounting with integrations such as Fortnox. Juni is a licensed payment institution under the oversight of the Swedish Financial Supervisory Authority (SFSA) and is backed by EQT Ventures. It exposes a regulatory PSD2 / Open Banking (ASPSP) API surface for third-party providers, but publishes no public product API, SDKs, or developer portal. This profile was added to the API Evangelist network as a portfolio lead and enriched by the pipeline.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/juni.png
layout: provider
modified: '2026-10-06'
name: Juni
nav: Providers
network: true
overview: 'Juni is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Banking, Spend Management, and Payments.


  Juni''s developer surface includes engineering blog, support, pricing, signup flow, and 12 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 18.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 20.4
      score: 12.3
      weight: 0.15
    base: 19.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.04
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 18.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: EU
      standard: psd2
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 12.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/juni/juni-2026-10-11T190843.png
security:
- kind: domain-security
  name: Juni Domain Security
  slug: juni-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Juni Trust Center
  slug: juni-trust-center
  summary_line: ISO 27001, PCI DSS, GDPR
slug: juni
tags:
- Company
- Fintech
- Banking
- Spend Management
- Payments
- E-Commerce
- Corporate Cards
- Open Banking
- Sweden
website: https://www.juni.co/
---
