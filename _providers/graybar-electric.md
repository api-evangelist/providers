---
access_model:
  confidence: medium
  label: Gated
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://apiportal-snd.graybar.com/signin
  - https://apiportal-snd.graybar.com/developer/apis?api-version=2022-04-01-preview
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
- description: Graybar's Azure API Management developer portal. The portal is publicly reachable and serves a sign-in/sign-up flow and a single published product ("Starter", the Azure APIM default), but the anonymou
  name: Graybar API Portal
  slug: graybar-electric-api-portal
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/graybar-electric/plans/graybar-electric-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/graybar-electric-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/graybar-electric/rate-limits/graybar-electric-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/graybar-electric-rate-limits.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://apiportal-snd.graybar.com/developer/products?api-version=2022-04-01-preview
- group: company
  title: ''
  type: Website
  url: https://www.graybar.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/graybar
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/graybar
- group: operate
  title: ''
  type: Support
  url: https://www.graybar.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.graybar.com/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.graybar.com/website-terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.graybar.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/graybar-electric/security/graybar-electric-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/graybar-electric-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/graybar-electric/llms/graybar-electric-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/graybar-electric-llms.txt
- group: commercial
  href: https://artifacts.apis.io/graybar-electric/terms/graybar-electric-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/graybar-electric-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/graybar-electric/privacy/graybar-electric-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/graybar-electric-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/graybar-electric/eligibility/graybar-electric-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/graybar-electric-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/graybar-electric/ai-preferences/graybar-electric-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/graybar-electric-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/graybar-electric/data-license/graybar-electric-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/graybar-electric-data-license.yml
coverage:
  checked: '2026-08-28'
  detail: Graybar runs its own Azure API Management developer portal at apiportal-snd.graybar.com, and search engines have indexed descriptions of real APIs on it (material availability by location, orders and quotes for a customer, frequently-purchased materials), but the portal's anonymous API catalog returns an empty list and /developer/identity returns 401 — every API definition, reference and specification sits behind a developer-account sign-in, so nothing is readable without credentials.
  evidence:
  - status: 200
    url: https://apiportal-snd.graybar.com/developer/apis?api-version=2022-04-01-preview
  - status: 401
    url: https://apiportal-snd.graybar.com/developer/identity?api-version=2022-04-01-preview
  - status: 200
    url: https://apiportal-snd.graybar.com/signin
  - status: 0
    url: https://b2b.graybar.com/
  reason: partner-login
  state: gated
created: '2026-03-21'
description: 'Graybar Electric Company is an employee-owned Fortune 500 distributor of electrical, communications, and data networking products and a provider of related supply chain management and logistics services. Graybar serves contractors, industrial plants, utilities, institutions and commercial customers across North America through a network of distribution centers and branches, and supports customer e-procurement through EDI, XML and PunchOut system-to-system integration. Graybar operates an Azure API Management developer portal at apiportal-snd.graybar.com, but publishes no API to anonymous visitors: the portal''s API catalog is empty without a sign-in.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/graybar-electric.png
layout: provider
modified: '2026-08-28'
name: Graybar Electric
nav: Providers
network: true
overview: 'Graybar Electric is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fortune 500, Distribution, Electrical, Data Networking, and Supply Chain.


  Graybar Electric''s developer surface includes pricing, support, engineering blog, and 14 more developer resources.'
plans:
- name: Graybar Electric Plans Pricing
  plan_count: 1
  slug: graybar-electric-plans-pricing
press:
- date: ''
  title: Graybar names a new executive for AI, digital transformation
  url: https://www.digitalcommerce360.com/2025/07/02/graybar-new-executive-ai-digital-transformation-ecommerce-growth/
- date: ''
  title: 2024 annual report
  url: https://www.sec.gov/Archives/edgar/data/205402/000020540225000017/Graybar_2024_ARS_Flatnd.pdf
- date: ''
  title: 'Graybar Electric: Seven Steps to Industry 4.0'
  url: https://www.proquest.com/docview/2333685394/2D3102A2EC9D415APQ/3
- date: ''
  title: Information Statement (Form DEF 14C)
  url: https://www.publicnow.com/view/4314BC4AFE8EA53637A0863B509C926C0645572D
- date: ''
  title: Explore how Graybar stays connected to customers
  url: https://www.sap.com/asset/dynamic/2025/03/febfef39-f87e-0010-bca6-c68f7e60039b.html
random_paper: 32
rate_limits:
- limit_count: 2
  name: Graybar Electric Rate Limits
  slug: graybar-electric-rate-limits
score:
  band: emerging
  composite: 24.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 24.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.16
  coverage:
    artifact_dirs: 18
    catalog_earned: 48.0
    catalog_earned_first_party: 16.0
    catalog_gap: 67.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 23.8
  previous_composite: 24.2
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Graybar Electric Domain Security
  slug: graybar-electric-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
slug: graybar-electric
tags:
- Fortune 500
- Distribution
- Electrical
- Data Networking
- Supply Chain
- Logistics
- B2B eCommerce
- EDI
- Punchout
- Industrial
website: https://www.graybar.com
---
