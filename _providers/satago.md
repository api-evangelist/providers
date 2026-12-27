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
artifact_total: 1
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.satago.com/feed/
- group: auth
  href: https://artifacts.apis.io/satago/security/satago-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/satago-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://satago.com
- group: commercial
  title: ''
  type: Pricing
  url: https://satago.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://satago.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://satago.com/support/
- group: start
  title: ''
  type: SignUp
  url: https://app.satago.com/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://satago.com/legal/privacypolicy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://help.satago.com/wiki
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/satago
- group: other
  href: https://artifacts.apis.io/satago/privacy/satago-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/satago-privacy-policy.yml
created: '2026-07-17'
description: 'Satago is a UK financial-technology platform offering a three-in-one cash flow management solution for small and medium-sized businesses: Risk Insights (real-time credit checks, risk bands, and suggested credit limits), Credit Control (automated invoice chasing with customizable email and SMS reminder sequences, statements, and late-fee handling), and Invoice Finance (fast, flexible funding with advance rates up to 90% on single or multiple invoices, offered as both selective and full facilities). The platform synchronizes with 300+ accounting packages including Sage, Xero, QuickBooks, KashFlow, and FreeAgent to keep debtor data current. Satago sells to businesses directly and through partners; it does not currently publish a public developer API, consuming the accounting platforms'' APIs rather than exposing its own.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/satago.png
layout: provider
modified: '2026-10-06'
name: Satago
nav: Providers
network: true
overview: 'Satago is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Invoice Finance, Credit Control, and Cash Flow.


  Satago''s developer surface includes pricing, engineering blog, support, signup flow, and 7 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 14.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.44
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 14.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/satago/satago-2026-09-02T154424.png
security:
- kind: domain-security
  name: Satago Domain Security
  slug: satago-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: satago
tags:
- Company
- Fintech
- Invoice Finance
- Credit Control
- Cash Flow
- Accounts Receivable
- Lending
- Credit Risk
- United Kingdom
website: https://satago.com
---
