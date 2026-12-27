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
- group: auth
  href: https://artifacts.apis.io/exactera/security/exactera-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/exactera-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://exactera.com/trust/
- group: company
  title: ''
  type: Website
  url: https://exactera.com/
- group: company
  title: ''
  type: About
  url: https://exactera.com/about/
- group: commercial
  title: ''
  type: Pricing
  url: https://exactera.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://exactera.com/news/
- group: operate
  title: ''
  type: Support
  url: https://exactera.com/contact/
- group: start
  title: ''
  type: Login
  url: https://exactera.com/client-portal/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://exactera.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://exactera.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/exactera/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCp4X0xg24H77oevQBdfYmTw
- group: auth
  href: https://artifacts.apis.io/exactera/security/exactera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exactera-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/exactera/well-known/exactera-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/exactera-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/exactera/terms/exactera-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/exactera-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/exactera/privacy/exactera-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/exactera-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/exactera/compliance/exactera-compliance.yml
  title: ''
  type: Attestations
  url: compliance/exactera-compliance.yml
- group: other
  href: https://artifacts.apis.io/exactera/eligibility/exactera-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/exactera-eligibility.yml
created: '2026-07-17'
description: Exactera is a corporate tax technology and advisory company that pairs AI-powered software with expert tax professionals to help multinational corporations manage the full corporate tax lifecycle. Its SaaS platform and services span transfer pricing compliance and benchmarking, R&D tax credits, fixed-asset depreciation, indirect (sales and use) tax advisory, tax provision, and the RoyaltyStat royalty-rate and transfer-pricing data platform. Exactera automates documentation, benchmarking studies, and regulatory reporting so tax and finance teams can reduce audit exposure and meet global compliance requirements. Backed by Insight Partners, the company serves enterprise tax departments and advisory firms worldwide.
image: https://exactera.com/wp-content/uploads/2023/05/OG_image.jpg
layout: provider
modified: '2026-07-19'
name: Exactera
nav: Providers
network: true
overview: 'Exactera is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Tax, Tax Technology, Transfer Pricing, and Tax Compliance.


  Exactera''s developer surface includes pricing, engineering blog, support, YouTube channel, and 14 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 18.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.71
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  previous_composite: 18.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/exactera/exactera-2026-07-25T213831.png
security:
- kind: domain-security
  name: Exactera Domain Security
  slug: exactera-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Exactera Trust Center
  slug: exactera-trust-center
  summary_line: ISO 27001, GDPR
slug: exactera
tags:
- Company
- Tax
- Tax Technology
- Transfer Pricing
- Tax Compliance
- Regulatory Compliance
- Financial Services
- R&D Tax Credits
- Software-as-a-Service
- Artificial Intelligence
- Compliance
- Global
website: https://exactera.com/
---
