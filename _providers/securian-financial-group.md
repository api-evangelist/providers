---
access_model:
  confidence: high
  label: Partner/sales-gated — API access is arranged through a sales or partner agreement
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://www.securian.com/employers/flexible-administration/strategic-partnerships/securian-platform-connect.html
  - https://www.securian.com/financial-institutions/products-solutions/embedded-technology-solutions.html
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
    dynamic_client_registration: true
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.securian.com/legal-information.html
- group: auth
  href: https://artifacts.apis.io/securian-financial-group/security/securian-financial-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/securian-financial-group-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/securian-financial
- group: company
  title: ''
  type: Website
  url: https://www.securian.com/
- group: company
  title: ''
  type: Blog
  url: https://www.securian.com/about-us/newsroom/news-releases.html
- group: operate
  title: ''
  type: Support
  url: https://www.securian.com/contact-us.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.securian.com/privacy-notices.html
- group: agent
  href: https://artifacts.apis.io/securian-financial-group/well-known/securian-financial-group-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/securian-financial-group-well-known.yml
- group: other
  title: ''
  type: OpenIDConnect
  url: https://sso.securian.com/.well-known/openid-configuration
- group: auth
  href: https://artifacts.apis.io/securian-financial-group/authentication/securian-financial-group-authentication.yml
  title: ''
  type: Authentication
  url: authentication/securian-financial-group-authentication.yml
- group: auth
  href: https://artifacts.apis.io/securian-financial-group/scopes/securian-financial-group-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/securian-financial-group-scopes.yml
- group: design
  href: https://artifacts.apis.io/securian-financial-group/conformance/securian-financial-group-conformance.yml
  title: ''
  type: Conformance
  url: conformance/securian-financial-group-conformance.yml
- group: build
  href: https://artifacts.apis.io/securian-financial-group/packages/securian-financial-group-packages.yml
  title: ''
  type: Packages
  url: packages/securian-financial-group-packages.yml
- group: commercial
  href: https://artifacts.apis.io/securian-financial-group/plans/securian-financial-group-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/securian-financial-group-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/securian-financial-group/rate-limits/securian-financial-group-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/securian-financial-group-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/securian-financial-group/llms/securian-financial-group-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/securian-financial-group-llms.txt
- group: commercial
  href: https://artifacts.apis.io/securian-financial-group/terms/securian-financial-group-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/securian-financial-group-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/securian-financial-group/privacy/securian-financial-group-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/securian-financial-group-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/securian-financial-group/eligibility/securian-financial-group-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/securian-financial-group-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/securian-financial-group/data-license/securian-financial-group-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/securian-financial-group-data-license.yml
created: '2026-04-07'
description: Securian Financial Group is a Minnesota-based mutual holding company providing life insurance, annuities, retirement plan solutions, investment management, group and workplace benefits, and credit-union and bank insurance programs to individuals, employers and financial institutions. Securian runs production API infrastructure — a Kong gateway at api.securian.com and AWS API Gateway hosts at api.connect.securian.com and api.lifebenefits.com — and markets API integrations through Securian Platform Connect (group benefits, aligned to LIMRA LDEx EOIS and BEM) and FlexTech (embedded payment protection for digital lenders), but publishes no developer portal, no API contract and no SDK. Its only anonymously readable machine-readable document is the OpenID Connect / OAuth 2.0 discovery metadata served by its PingFederate authorization server at sso.securian.com.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/securian-financial-group.png
layout: provider
modified: '2026-09-06'
name: Securian Financial Group
nav: Providers
network: true
overview: 'Securian Financial Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fortune 1000, Financial Services, Insurance, Life Insurance, and Annuities.


  Securian Financial Group''s developer surface includes engineering blog, support, authentication, and 17 more developer resources.'
plans:
- name: Securian Financial Group Plans Pricing
  plan_count: 0
  slug: securian-financial-group-plans-pricing
press:
- date: ''
  title: Artificial Intelligence
  url: https://www.securian.com/about-us/sustainability/inspiring-trust/artificial-intelligence.html
- date: ''
  title: Securian Financial Launches Industry-First AI-Enabled ...
  url: https://www.businesswire.com/news/home/20260203881829/en/Securian-Financial-Launches-Industry-First-AI-Enabled-Instant-Decision-and-Payment-Capabilities-for-Supplemental-Health-Insurance-Claims
- date: ''
  title: Securian Financial and Reclaim Health Now Paying Auto- ...
  url: https://www.securian.com/about-us/newsroom/news-releases/securian-financial-reclaim-health-paying-auto-substantiated-claims.html
- date: ''
  title: Digital Capabilities
  url: https://www.securian.com/employers/employee-engagement/digital-capabilities.html
- date: ''
  title: Securian Financial Group
  url: https://www.cuinsight.com/companies/securian-financial-group/
random_paper: 38
rate_limits:
- limit_count: 0
  name: Securian Financial Group Rate Limits
  slug: securian-financial-group-rate-limits
scopes:
- name: Securian Financial Group Scopes
  scope_count: 7
  slug: securian-financial-group-scopes
  summary_line: 7 scopes
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 16.6
      score: 26.2
      weight: 0.15
    base: 15.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.66
  coverage:
    artifact_dirs: 20
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 16.7
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 26.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/securian-financial-group/securian-financial-group-2026-10-11T125633.png
security:
- kind: authentication
  name: Securian Financial Group Authentication
  slug: securian-financial-group-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Securian Financial Group Domain Security
  slug: securian-financial-group-domain-security
  summary_line: TLSv1.3 · DMARC
slug: securian-financial-group
tags:
- Fortune 1000
- Financial Services
- Insurance
- Life Insurance
- Annuities
- Retirement
- Group Benefits
- Employee Benefits
website: https://www.securian.com/
---
