---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Access BGOV legislative, regulatory, and government contracting data programmatically. Retrieve bill tracking, regulatory actions, federal contract awards, and lobbying disclosures for integration int
  name: Bloomberg Government Data API
  slug: bgov-data-api
- description: Access federal contract award data, procurement intelligence, and vendor spending data. Track USASpending.gov data enriched with Bloomberg analytics for competitive intelligence and business developme
  name: BGOV Government Contracting Intelligence
  slug: bgov-contracting-api
artifact_total: 16
common:
- group: auth
  title: ''
  type: Security
  url: https://www.bloomberg.com/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/bloomberg-government-bgov/well-known/bloomberg-government-bgov-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomberg-government-bgov-www-security.txt
- group: agent
  href: https://artifacts.apis.io/bloomberg-government-bgov/well-known/bloomberg-government-bgov-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bloomberg-government-bgov-well-known.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-government-bgov/hosts/bloomberg-government-bgov-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/bloomberg-government-bgov-hosts.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-government-bgov/vendors/bloomberg-government-bgov-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/bloomberg-government-bgov-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bloomberg-government-bgov/security/bloomberg-government-bgov-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bloomberg-government-bgov-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-government-bgov/plans/bloomberg-government-bgov-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bloomberg-government-bgov-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bloomberg-government-bgov/rate-limits/bloomberg-government-bgov-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bloomberg-government-bgov-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-government-bgov/finops/bloomberg-government-bgov-finops.yml
  title: ''
  type: FinOps
  url: finops/bloomberg-government-bgov-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://about.bgov.com/insights/
- group: company
  title: ''
  type: BlogRSS
  url: https://about.bgov.com/insights/feed/
- group: other
  title: Bloomberg
  type: ParentCompany
  url: https://apis.io/providers/bloomberg/
- group: auth
  href: https://artifacts.apis.io/bloomberg-government-bgov/security/bloomberg-government-bgov-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bloomberg-government-bgov-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bloomberg-government
- group: start
  title: ''
  type: Portal
  url: https://www.bloomberg.com/professional/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bloomberg.com/notices/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bloomberg.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://about.bgov.com/contact/
- group: commercial
  href: https://artifacts.apis.io/bloomberg-government-bgov/terms/bloomberg-government-bgov-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bloomberg-government-bgov-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-government-bgov/eligibility/bloomberg-government-bgov-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bloomberg-government-bgov-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bloomberg-government-bgov/ai-preferences/bloomberg-government-bgov-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bloomberg-government-bgov-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-government-bgov/data-license/bloomberg-government-bgov-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bloomberg-government-bgov-data-license.yml
- group: company
  title: ''
  type: Website
  url: https://about.bgov.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://about.bgov.com/request-pricing/
coverage:
  checked: '2026-11-25'
  detail: Bloomberg Government sells BGOV as a subscription research terminal behind demo and pricing request forms; the api.bgov.com host recorded by an earlier pass does not resolve in DNS and no developer docs, spec or API page is published on about.bgov.com.
  evidence:
  - status: 0
    url: https://api.bgov.com/
  - status: 200
    url: https://about.bgov.com/contact/
  - status: 200
    url: https://about.bgov.com/
  - status: 200
    url: https://about.bgov.com/insights/feed/
  reason: no-developer-program
  state: none
created: '2024-01-01'
description: Bloomberg Government (BGOV) is a comprehensive intelligence platform for professionals working at the intersection of government and business. BGOV provides legislative tracking, regulatory intelligence, government contracting data, federal budget analysis, and policy research tools. It offers APIs and data feeds for integrating government and regulatory data into enterprise workflows.
features:
- description: Real-time tracking of bills, hearings, and committee activity across Congress.
  name: Legislative Tracking
- description: Monitor federal agency rulemaking, proposed rules, and final regulations.
  name: Regulatory Intelligence
- description: Federal contract awards, task orders, and spending analysis.
  name: Government Contracting Data
- description: Appropriations tracking, budget requests, and spending trends.
  name: Federal Budget Analysis
- description: Lobbying registrations, disclosures, and advocacy activity tracking.
  name: Lobbying Disclosure Data
finops:
- has_sources: false
  method: generated
  name: Bloomberg Government (BGOV) Finops
  primary_unit: request
  service_category: API
  slug: bloomberg-government-bgov-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bloomberg-government-bgov.png
layout: provider
modified: '2026-11-25'
name: Bloomberg Government (BGOV)
nav: Providers
network: true
overview: 'Bloomberg Government (BGOV) is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Government, Legislative, Regulatory, Government Contracting, and Federal Budget.


  Bloomberg Government (BGOV)''s developer surface includes engineering blog, developer portal, support, pricing, and 20 more developer resources.'
plans:
- name: Bloomberg Government (BGOV) Plans Pricing
  plan_count: 3
  slug: bloomberg-government-bgov-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 5
  name: Bloomberg Government (BGOV) Rate Limits
  slug: bloomberg-government-bgov-rate-limits
score:
  band: emerging
  composite: 23.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.11
      facet: regulatory
      mean: 13.3
      score: 27.4
      weight: 0.15
    base: 20.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.0
  coverage:
    artifact_dirs: 20
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 67.9
    operational_transparency: 16.7
  previous_composite: 23.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bloomberg-government-bgov/bloomberg-government-bgov-2026-06-20T173440.png
security:
- kind: domain-security
  name: Bloomberg Government (BGOV) Domain Security
  slug: bloomberg-government-bgov-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Bloomberg Government (BGOV) Vulnerability Disclosure
  slug: bloomberg-government-bgov-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: bloomberg-government-bgov
tags:
- Government
- Legislative
- Regulatory
- Government Contracting
- Federal Budget
- Policy Research
- Bloomberg
use_cases:
- description: Track legislation and regulatory developments affecting business interests.
  name: Government Relations
- description: Identify contracting opportunities and analyze competitor awards.
  name: Federal Contracting
- description: Deep research on policy developments and their business implications.
  name: Policy Research
- description: Monitor regulatory changes for compliance and risk management.
  name: Compliance Monitoring
website: https://about.bgov.com/
---
