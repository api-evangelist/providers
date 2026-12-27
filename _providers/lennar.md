---
access_model:
  confidence: low
  label: Enterprise · Requires approval
  onboarding: approval
  pricing: enterprise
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Azure API Management developer portal for Lennar Corporation. Allows developers to discover Lennar APIs, sign up for an API key, read the auto-generated reference, and exercise endpoints from the API '
  name: Lennar Corporation Developer Portal
  slug: lennar-corporation-developer-portal
- description: Lennar Mortgage, LLC is listed as a Fannie Mae technology integration partner using Fannie Mae's lending APIs. The technical contract is owned by Fannie Mae; Lennar Mortgage is the consumer.
  name: Lennar Mortgage Fannie Mae Integration
  slug: lennar-mortgage-fannie-mae
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/lennar/plans/lennar-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lennar-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lennar/rate-limits/lennar-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lennar-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lennar/finops/lennar-finops.yml
  title: ''
  type: FinOps
  url: finops/lennar-finops.yml
- group: auth
  href: https://artifacts.apis.io/lennar/security/lennar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lennar-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lennar
- group: company
  title: ''
  type: Website
  url: https://www.lennar.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://azu-lndscapmu01e.portal.azure-api.net/
- group: company
  title: ''
  type: InvestorRelations
  url: https://investor-marketplace.lennar.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lennar.com/privacypolicy
- group: other
  title: ''
  type: BusinessInquiries
  url: https://www.lennar.com/contact/business-inquiry
- group: other
  href: https://artifacts.apis.io/lennar/privacy/lennar-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lennar-privacy-policy.yml
created: '2026-03-21'
description: Lennar Corporation is a Fortune 500 company and one of the leading homebuilders of new homes for sale in the United States. Lennar operates an internal Azure-hosted API Management developer portal where Lennar developers and partners discover and consume Lennar Corporation APIs. Public OpenAPI artifacts have not been observed; access generally requires sign-in and partner approval.
finops:
- has_sources: true
  method: generated
  name: Lennar Finops
  primary_unit: ''
  service_category: Real Estate / API
  slug: lennar-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lennar.png
layout: provider
modified: '2026-04-28'
name: Lennar
nav: Providers
network: true
overview: Lennar is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Homebuilder, Real Estate, Fortune 500, and Mortgage.
plans:
- name: Lennar Plans Pricing
  plan_count: 1
  slug: lennar-plans-pricing
press:
- date: ''
  title: Lennar Sees a $92M Increase and Saves $650K in Costs
  url: https://3cloudsolutions.com/case-studies/lennar-increases-revenue-with-azure-data-warehouse/
- date: ''
  title: Q4-2025 LEN Earnings Call Transcript
  url: https://investors.lennar.com/~/media/Files/L/Lennar-IR-V3/reports-and-presentations/len-q4-25-earnings-call-transcript.pdf
- date: ''
  title: Lennar builds faster, smarter homebuying journeys with ...
  url: https://www.salesforce.com/customer-stories/lennar/
- date: ''
  title: len-4q24-10-k.pdf
  url: https://investors.lennar.com/~/media/Files/L/Lennar-IR-V3/documents/earnings-releases/len-4q24-10-k.pdf
- date: ''
  title: 'Lennar: Statement on Land-Light Strategy'
  url: https://www.prnewswire.com/news-releases/lennar-statement-on-land-light-strategy-302728846.html
random_paper: 0
rate_limits:
- limit_count: 1
  name: Lennar Rate Limits
  slug: lennar-rate-limits
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 13.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.9
  coverage:
    artifact_dirs: 10
    catalog_earned: 31.0
    catalog_earned_first_party: 0.0
    catalog_gap: 84.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 11.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lennar/lennar-2026-06-20T184422.png
security:
- kind: domain-security
  name: Lennar Domain Security
  slug: lennar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lennar
tags:
- Homebuilder
- Real Estate
- Fortune 500
- Mortgage
website: https://www.lennar.com
---
