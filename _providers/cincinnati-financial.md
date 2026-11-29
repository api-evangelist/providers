---
access_model:
  confidence: medium
  gated: partner
  gated_source:
  - tag:No Public API
  - description
  label: No fee at present, but access is granted only after a named individual at a named organization accepts the API Terms and Conditions Agreement and Cincinnati responds.
  onboarding: unknown
  pricing: free
  public: false
  source:
  - https://www.cinfin.com/legal/api-terms-conditions-acceptance
  - https://edge.sitecorecloud.io/cincinna-x33xq9h6/media/Project/Cincinnati-Financial/CinFin/Files/api-terms-conditions.pdf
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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/cincinnati-financial/security/cincinnati-financial-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cincinnati-financial-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cincinnati-financial/security/cincinnati-financial-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cincinnati-financial-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cinfin.com/
- group: company
  title: ''
  type: About
  url: https://www.cinfin.com/about-us
- group: other
  title: ''
  type: AgentLocator
  url: https://www.cinfin.com/cincinnati-insurance-agents
- group: start
  title: ''
  type: PolicyholderPortal
  url: https://onlineservice.cinfin.com/b2c/Account_Self_Service/Login.aspx
- group: other
  title: ''
  type: MobileApp
  url: https://www.cinfin.com/mobile
- group: other
  title: ''
  type: Claims
  url: https://www.cinfin.com/contact-us/claims
- group: operate
  title: ''
  type: Support
  url: https://www.cinfin.com/contact-us/online-services-support
- group: operate
  title: ''
  type: FAQ
  url: https://www.cinfin.com/contact-us/faq
- group: other
  title: ''
  type: Accessibility
  url: https://www.cinfin.com/legal-footer/accessibility
- group: operate
  title: ''
  type: Contact
  url: https://www.cinfin.com/contact-us
- group: agent
  href: https://artifacts.apis.io/cincinnati-financial/well-known/cincinnati-financial-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cincinnati-financial-well-known.yml
- group: auth
  href: https://artifacts.apis.io/cincinnati-financial/well-known/cincinnati-financial-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cincinnati-financial-security.txt
- group: auth
  href: https://artifacts.apis.io/cincinnati-financial/security/cincinnati-financial-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/cincinnati-financial-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/cincinnati-financial/plans/cincinnati-financial-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cincinnati-financial-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cincinnati-financial/rate-limits/cincinnati-financial-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cincinnati-financial-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/cincinnati-financial/conformance/cincinnati-financial-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cincinnati-financial-conformance.yml
- group: build
  href: https://artifacts.apis.io/cincinnati-financial/packages/cincinnati-financial-packages.yml
  title: ''
  type: Packages
  url: packages/cincinnati-financial-packages.yml
- group: agent
  href: https://artifacts.apis.io/cincinnati-financial/llms/cincinnati-financial-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cincinnati-financial-llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cinfin.com/legal-footer/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cinfin.com/legal-footer/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://blog.cinfin.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.cinfin.com/legal/api-terms-conditions-acceptance
- group: commercial
  href: https://artifacts.apis.io/cincinnati-financial/terms/cincinnati-financial-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cincinnati-financial-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cincinnati-financial/eligibility/cincinnati-financial-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cincinnati-financial-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cincinnati-financial/ai-preferences/cincinnati-financial-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cincinnati-financial-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cincinnati-financial/data-license/cincinnati-financial-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cincinnati-financial-data-license.yml
coverage:
  checked: '2026-09-05'
  detail: Cincinnati Insurance does run an API program — it publishes an API Terms and Conditions Agreement licensing "the Cincinnati Insurance APIs" and charges no fee for them — but the only public page in its 231-URL sitemap that touches the program is an acceptance form that collects name, email, title and organization behind a reCAPTCHA and answers "We'll be in contact with you shortly"; the per-API "API Policy" documentation the agreement incorporates by reference nine times is never published, and no OpenAPI, reference, base URL or auth scheme is reachable anonymously on any cinfin.com host.
  evidence:
  - status: 200
    url: https://www.cinfin.com/legal/api-terms-conditions-acceptance
  - status: 200
    url: https://edge.sitecorecloud.io/cincinna-x33xq9h6/media/Project/Cincinnati-Financial/CinFin/Files/api-terms-conditions.pdf
  - status: 302
    url: https://cincilink.cinfin.com/
  - status: 404
    url: https://www.cinfin.com/llms.txt
  - status: 0
    url: https://api.cinfin.com/openapi.json
  reason: sales-gate
  state: gated
created: '2025-02-21'
description: 'Cincinnati Financial Corporation (NASDAQ: CINF) is a property and casualty insurance holding company in Fairfield, Ohio, whose subsidiaries — The Cincinnati Insurance Company, The Cincinnati Indemnity Company, The Cincinnati Casualty Company, The Cincinnati Specialty Underwriters Insurance Company and The Cincinnati Life Insurance Company — market business, home, auto and life insurance plus fixed annuities exclusively through independent insurance agencies. Cincinnati Insurance does run an API program for integration partners: it publishes an API Terms and Conditions Agreement licensing "the Cincinnati Insurance APIs" and charges no fee at present. But that agreement is a legal instrument only — it names no protocol, endpoint or auth scheme, and the per-API "API Policy" it incorporates by reference is never published. Access starts with an acceptance form, after which Cincinnati contacts the applicant; there is no developer portal, public reference or machine-readable contract.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cincinnati-financial.png
layout: provider
modified: '2026-09-05'
name: Cincinnati Financial
nav: Providers
network: true
overview: 'Cincinnati Financial is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Auto Insurance, Business Insurance, Financial Services, Home Insurance, and Independent Agency.


  Cincinnati Financial''s developer surface includes support, FAQ, engineering blog, signup flow, and 24 more developer resources.'
plans:
- name: Cincinnati Financial Plans Pricing
  plan_count: 0
  slug: cincinnati-financial-plans-pricing
press:
- date: ''
  title: Cincinnati Financial Reports Second-Quarter 2025 Results
  url: https://investors.cinfin.com/2025-07-28-Cincinnati-Financial-Reports-Second-Quarter-2025-Results
- date: ''
  title: Cincinnati Financial shareholders reelect board - CINF
  url: https://www.stocktitan.net/news/CINF/cincinnati-financial-corporation-holds-shareholders-and-directors-2zkm6xgkc13f.html
- date: ''
  title: Cincinnati Financial Reports Fourth-Quarter and Full-Year ...
  url: https://www.prnewswire.com/news-releases/cincinnati-financial-reports-fourth-quarter-and-full-year-2025-results-302682915.html
- date: ''
  title: cinf-20260502
  url: https://www.sec.gov/Archives/edgar/data/20286/000002028626000030/cinf-20260502.htm
- date: ''
  title: News Releases
  url: https://investors.cinfin.com/2026-01-30-Cincinnati-Financial-Corporation-Increases-Regular-Quarterly-Cash-Dividend
random_paper: 6
rate_limits:
- limit_count: 0
  name: Cincinnati Financial Rate Limits
  slug: cincinnati-financial-rate-limits
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.79
      facet: regulatory
      mean: 16.6
      score: 21.9
      weight: 0.15
    base: 15.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.19
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.8
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 16.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 21.9
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cincinnati-financial/cincinnati-financial-2026-06-20T174346.png
security:
- kind: domain-security
  name: Cincinnati Financial Domain Security
  slug: cincinnati-financial-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Cincinnati Financial Vulnerability Disclosure
  slug: cincinnati-financial-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: cincinnati-financial
tags:
- Auto Insurance
- Business Insurance
- Financial Services
- Home Insurance
- Independent Agency
- Insurance
- Life Insurance
- Property and Casualty
- Fortune 1000
website: https://www.cinfin.com/
---
