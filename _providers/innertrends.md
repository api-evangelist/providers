---
access_model:
  confidence: low
  label: Paid · Requires approval
  onboarding: approval
  pricing: paid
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
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://www.innertrends.com
- group: company
  title: ''
  type: Blog
  url: https://www.innertrends.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.innertrends.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.innertrends.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.innertrends.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.innertrends.com/privacy
- group: auth
  title: ''
  type: Compliance
  url: https://www.innertrends.com/security
- group: auth
  title: ''
  type: Security
  url: https://www.innertrends.com/security
- group: auth
  href: https://artifacts.apis.io/innertrends/security/innertrends-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/innertrends-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/innertrends/security/innertrends-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/innertrends-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/innertrends/security/innertrends-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/innertrends-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/InnerTrends
- group: commercial
  href: https://artifacts.apis.io/innertrends/plans/innertrends-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/innertrends-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/innertrends/llms/innertrends-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/innertrends-llms.txt
- group: commercial
  href: https://artifacts.apis.io/innertrends/terms/innertrends-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/innertrends-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/innertrends/privacy/innertrends-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/innertrends-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/innertrends/compliance/innertrends-compliance.yml
  title: ''
  type: Attestations
  url: compliance/innertrends-compliance.yml
- group: other
  href: https://artifacts.apis.io/innertrends/eligibility/innertrends-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/innertrends-eligibility.yml
coverage:
  checked: '2026-08-13'
  detail: InnerTrends now sells data-warehouse and analysis services rather than software — its old product-analytics SaaS and its developer surface are gone (support.innertrends.com, api., app., docs. and developers.innertrends.com no longer resolve in DNS), the marketing site is WordPress with the REST API disabled, and the only public code is a deployment script that stands a data pipeline up inside the CUSTOMER'S own Google Cloud project.
  evidence:
  - status: 404
    url: https://www.innertrends.com/openapi.json
  - status: 404
    url: https://www.innertrends.com/wp-json/
  - status: 404
    url: https://www.innertrends.com/.well-known/agent-card.json
  - status: 404
    url: https://www.innertrends.com/api
  - status: 200
    url: https://www.innertrends.com/pricing
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: InnerTrends is a UK-based analytics and data consultancy that operates as a fractional data department for SaaS marketing and growth teams. Founded in 2015 and based in Norwich, England, it builds a marketing and growth data warehouse that consolidates customer and attribution data, delivers custom reports and customer-journey deep-dive analyses, and provides tracking and measurement consulting for product-led and subscription businesses. The company is ISO 27001 certified and GDPR compliant. It was surfaced as a portfolio company of 500 Global and added to the API Evangelist network for enrichment. As of this pass it does not publish a public developer API, documentation, or SDKs.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/innertrends.png
layout: provider
modified: '2026-08-13'
name: Innertrends
nav: Providers
network: true
overview: 'Innertrends is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Analytics, Product Analytics, Marketing, and Growth.


  Innertrends'' developer surface includes engineering blog, pricing, support, and 15 more developer resources.'
plans:
- name: Innertrends Plans Pricing
  plan_count: 5
  slug: innertrends-plans-pricing
random_paper: 36
score:
  band: emerging
  composite: 25.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 15.1
      score: 23.1
      weight: 0.15
    base: 24.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.74
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 25.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/innertrends/innertrends-2026-07-25T222456.png
security:
- kind: domain-security
  name: Innertrends Domain Security
  slug: innertrends-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Innertrends Vulnerability Disclosure
  slug: innertrends-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Innertrends Trust Center
  slug: innertrends-trust-center
  summary_line: ISO 27001, GDPR
slug: innertrends
tags:
- Company
- Analytics
- Product Analytics
- Marketing
- Growth
- Data
- Software-as-a-Service
- Consulting
- Attribution
website: https://www.innertrends.com
---
