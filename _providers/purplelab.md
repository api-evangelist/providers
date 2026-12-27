---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Subscription-based, pre-built healthcare data feeds and scoring APIs that augment a client's internal datasets with PurpleLab's proprietary claims scoring, forecasting, ranking and segmentation. Purpl
  name: HealthNexus API Streams
  slug: healthnexus-api-streams
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://purplelab.com/
- group: other
  title: ''
  type: Platform
  url: https://purplelab.com/platform
- group: company
  title: ''
  type: About
  url: https://purplelab.com/company
- group: operate
  title: ''
  type: Support
  url: https://purplelab.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://purplelab.com/resources
- group: company
  title: ''
  type: BlogRSS
  url: https://purplelab.com/resources/rss.xml
- group: other
  title: ''
  type: Glossary
  url: https://purplelab.com/glossary
- group: company
  title: ''
  type: Careers
  url: https://purplelab.com/careers
- group: start
  title: ''
  type: Login
  url: https://healthnexus-sso.purplelab.com/login?domain=portal.purplelab.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://purplelab.com/terms-and-conditions-2026-01-29
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://purplelab.com/privacy
- group: commercial
  title: ''
  type: ProductPrivacyPolicy
  url: https://purplelab.com/product-privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/purplelab-inc/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/purplelabinc
- group: design
  href: https://artifacts.apis.io/purplelab/conformance/purplelab-conformance.yml
  title: ''
  type: Conformance
  url: conformance/purplelab-conformance.yml
- group: auth
  href: https://artifacts.apis.io/purplelab/conformance/purplelab-conformance.yml
  title: ''
  type: Compliance
  url: conformance/purplelab-conformance.yml
- group: auth
  href: https://artifacts.apis.io/purplelab/security/purplelab-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/purplelab-domain-security.yml
- group: build
  href: https://artifacts.apis.io/purplelab/packages/purplelab-packages.yml
  title: ''
  type: Packages
  url: packages/purplelab-packages.yml
- group: commercial
  href: https://artifacts.apis.io/purplelab/plans/purplelab-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/purplelab-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/purplelab/rate-limits/purplelab-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/purplelab-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/purplelab/lifecycle/purplelab-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/purplelab-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/purplelab/llms/purplelab-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/purplelab-llms.txt
- group: commercial
  href: https://artifacts.apis.io/purplelab/terms/purplelab-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/purplelab-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/purplelab/privacy/purplelab-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/purplelab-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/purplelab/eligibility/purplelab-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/purplelab-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/purplelab/data-license/purplelab-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/purplelab-data-license.yml
coverage:
  checked: '2026-08-26'
  detail: PurpleLab markets "HealthNexus API Streams" but has retired its product page (purplelab.com/api-streams/ now 404s), publishes no developer portal or reference anywhere in its 238-URL sitemap, and routes every access request through a contact-us form - while the live platform API gateway at api.healthnexus.io answers every anonymous request, including all spec and .well-known paths, with 403 {"message":"Forbidden"}.
  evidence:
  - status: 404
    url: https://purplelab.com/api-streams/
  - status: 403
    url: https://api.healthnexus.io/openapi.json
  - status: 404
    url: https://api.purplelab.com/openapi.json
  - status: 200
    url: https://purplelab.com/sitemap.xml
  - status: 307
    url: https://portal.purplelab.com/
  reason: sales-gate
  state: gated
created: '2026-08-26'
description: PurpleLab is a healthcare data and analytics company headquartered in Wayne, Pennsylvania, whose HealthNexus platform gives life sciences, advertising agencies, financial services, payers and providers no-code access to real-world data and real-world evidence. HealthNexus aggregates billions of medical and pharmacy claims alongside provider, eligibility, remittance, EHR and mortality data into the CLEAR RWD dataset, which PurpleLab states is certified to HIPAA de-identification standards under the Expert Determination method. Alongside the no-code platform the company has marketed HealthNexus API Streams — subscription pre-built data feeds and scoring APIs covering provider profiles, locations, credentials, affiliations, performance and efficiency scores, payer influence and patient risk adjustment. PurpleLab has raised roughly $68M including a $40M Series B led by Primus Capital with Edison Partners, and acquired KAID Health in 2025. No public developer portal, API reference,
  or machine-readable contract is published; the API and platform surfaces sit behind HealthNexus SSO.
image: https://purplelab.com/hubfs/PurpleLab-website/web-app-manifest-512x512.png
layout: provider
modified: '2026-08-26'
name: PurpleLab
nav: Providers
network: true
overview: 'PurpleLab is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Health Data, Real-World Data, Real-World Evidence, and Medical Claims.


  PurpleLab''s developer surface includes support, engineering blog, and 24 more developer resources.'
plans:
- name: PurpleLab Plans Pricing
  plan_count: 0
  slug: purplelab-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: PurpleLab Rate Limits
  slug: purplelab-rate-limits
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.46
      facet: regulatory
      mean: 12.1
      score: 15.2
      weight: 0.15
    base: 20.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.73
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 20.7
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/purplelab/purplelab-2026-09-02T152342.png
security:
- kind: authentication
  name: PurpleLab Authentication
  slug: purplelab-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: PurpleLab Domain Security
  slug: purplelab-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: purplelab
tags:
- Healthcare
- Health Data
- Real-World Data
- Real-World Evidence
- Medical Claims
- Pharmacy Claims
- Provider Data
- Healthcare Analytics
- Life Sciences
- Data Products
- HIPAA
- Company
website: https://purplelab.com/
---
