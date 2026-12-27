---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 7.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: A POST-only REST API for programmatically writing data into Marin. Five bulk endpoints — /campaigns, /groups, /keywords, /ads and /strategies — accept a JSON body containing a single "data" array of r
  name: Marin API
  slug: marin-api
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://www.marinsoftware.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.marinsoftware.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.marinsoftware.com/blog
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.marinsoftware.com/
- group: start
  title: ''
  type: Login
  url: https://one.marinsoftware.com
- group: start
  title: ''
  type: SignUp
  url: https://www.marinsoftware.com/marinone-free-trial
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.marinsoftware.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.marinsoftware.com/legal/privacy-policy
- group: auth
  href: https://artifacts.apis.io/marin-software/security/marin-software-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marin-software-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://support.marinsoftware.com/en_US/Managing_Campaigns/api
- group: docs
  title: ''
  type: APIReference
  url: https://support.marinsoftware.com/en_US/bulk-actions/marin-api
- group: operate
  title: ''
  type: Support
  url: https://support.marinsoftware.com/
- group: auth
  href: https://artifacts.apis.io/marin-software/authentication/marin-software-authentication.yml
  title: ''
  type: Authentication
  url: authentication/marin-software-authentication.yml
- group: design
  href: https://artifacts.apis.io/marin-software/conventions/marin-software-conventions.yml
  title: ''
  type: Conventions
  url: conventions/marin-software-conventions.yml
- group: design
  href: https://artifacts.apis.io/marin-software/data-model/marin-software-data-model.yml
  title: ''
  type: DataModel
  url: data-model/marin-software-data-model.yml
- group: design
  href: https://artifacts.apis.io/marin-software/errors/marin-software-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/marin-software-error-codes.yml
- group: operate
  href: https://artifacts.apis.io/marin-software/rate-limits/marin-software-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/marin-software-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/marin-software/lifecycle/marin-software-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/marin-software-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/marin-software/plans/marin-software-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/marin-software-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/marin-software/packages/marin-software-packages.yml
  title: ''
  type: Packages
  url: packages/marin-software-packages.yml
- group: design
  href: https://artifacts.apis.io/marin-software/conformance/marin-software-conformance.yml
  title: ''
  type: Conformance
  url: conformance/marin-software-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.marinsoftware.com/legal/data-processing-addendum
- group: agent
  href: https://artifacts.apis.io/marin-software/llms/marin-software-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/marin-software-llms.txt
- group: commercial
  href: https://artifacts.apis.io/marin-software/terms/marin-software-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/marin-software-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/marin-software/privacy/marin-software-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/marin-software-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/marin-software/eligibility/marin-software-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/marin-software-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/marin-software/data-license/marin-software-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/marin-software-data-license.yml
created: '2026-07-17'
description: Marin Software is a performance marketing and digital advertising management platform used by e-commerce brands, agencies, and enterprise marketers to plan, automate, and optimize paid media at scale across paid search, paid social, retail media, and app advertising channels. Its product line includes MarinOne (campaign management and automation), Marin Connect (marketing data collection and unification), Marin Ascend (cross-channel optimization), Marin for Agencies, and managed services. Marin publishes a POST-only REST write API — the Marin API, at https://api.marinsoftware.com/open-api version 0.1 — that pushes campaigns, groups, keywords, ads and strategies into the platform using HTTP Basic auth, documented only in the help center, plus a Marin Social API whose reference link no longer resolves. There is no OpenAPI, no SDK, no changelog and no status page, and the developer documentation portal has been decommissioned. Marin Software has been acquired by Zax Capital, which
  the company announces on its own homepage.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/marin-software.png
layout: provider
modified: '2026-08-12'
name: Marin Software
nav: Providers
network: true
overview: 'Marin Software is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MarTech, Advertising, Marketing, and Performance Marketing.


  Marin Software''s developer surface includes pricing, engineering blog, signup flow, documentation, API reference, support, authentication, and 20 more developer resources.'
plans:
- name: Marin Software Plans Pricing
  plan_count: 3
  slug: marin-software-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: Marin Software Rate Limits
  slug: marin-software-rate-limits
score:
  band: thin
  composite: 31.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    base: 30.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.89
  coverage:
    artifact_dirs: 21
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 31.9
  provenance:
    conformance: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/marin-software/marin-software-2026-07-25T230152.png
security:
- kind: authentication
  name: Marin Software Authentication
  slug: marin-software-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Marin Software Domain Security
  slug: marin-software-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: marin-software
tags:
- Company
- MarTech
- Advertising
- Marketing
- Performance Marketing
- Digital Advertising
- Paid Search
- Paid Social
- Retail Media
- Campaign Management
- Bid Management
- Bulk Upload
website: https://www.marinsoftware.com/
---
