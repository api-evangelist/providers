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
  href: https://artifacts.apis.io/kkr/security/kkr-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kkr-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kkr/security/kkr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kkr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kkr.com
- group: company
  title: ''
  type: About
  url: https://www.kkr.com/about
- group: company
  title: ''
  type: Investor Relations
  url: https://ir.kkr.com/
- group: company
  title: ''
  type: News
  url: https://www.kkr.com/news
- group: other
  title: ''
  type: Insights
  url: https://www.kkr.com/insights
- group: company
  title: ''
  type: Careers
  url: https://www.kkr.com/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.kkr.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kkr.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kkr.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kkr
- group: company
  title: ''
  type: Blog
  url: https://www.kkr.com/insights
- group: commercial
  href: https://artifacts.apis.io/kkr/terms/kkr-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kkr-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kkr/eligibility/kkr-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kkr-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/kkr/ai-preferences/kkr-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/kkr-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/kkr/data-license/kkr-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kkr-data-license.yml
created: '2026-03-21'
description: KKR & Co. Inc. is a leading global investment firm offering solutions in alternative assets spanning real estate, private credit, private equity, and infrastructure, as well as liquid credit, capital markets and insurance. KKR does not currently publish a public developer portal or open API program; this repository tracks the company in the API Evangelist Network for context, common properties, and future developer resource discovery.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kkr.png
layout: provider
modified: '2026-04-28'
name: KKR
nav: Providers
network: true
overview: 'KKR is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fortune 500, Private Equity, Asset Management, Investment, and Finance.


  KKR''s developer surface includes product news, engineering blog, and 15 more developer resources.'
press:
- date: ''
  title: Coder Secures $90M Series C Led by KKR to Advance ...
  url: https://coder.com/blog/90m-series-c-led-by-kkr-to-advance-secure-enterprise-ai-development
- date: ''
  title: '⚡ AI: KKR just committed $10B to build AI-dedicated power ...'
  url: https://www.facebook.com/cointelegraph/posts/-ai-kkr-just-committed-10b-to-build-ai-dedicated-power-plants-and-data-centers/1283616507278508/
- date: ''
  title: 'Beyond the Bubble: Why AI Infrastructure Will Compound ...'
  url: https://www.kkr.com/insights/ai-infrastructure
- date: ''
  title: KKR Invests in Fresha, the Leading AI-Powered Platform ...
  url: https://www.businesswire.com/news/home/20260521291161/en/KKR-Invests-in-Fresha-the-Leading-AI-Powered-Platform-for-Beauty-and-Wellness-at-%241bn-Valuation
- date: ''
  title: KKR Invests in Fresha, the Leading AI-Powered Platform ...
  url: https://lasvegassun.com/news/2026/may/21/kkr-invests-in-fresha-the-leading-ai-powered-platf/
random_paper: 8
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    base: 10.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.97
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 9.5
  previous_composite: 11.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kkr/kkr-2026-06-20T184054.png
security:
- kind: domain-security
  name: KKR Domain Security
  slug: kkr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: KKR Vulnerability Disclosure
  slug: kkr-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: kkr
tags:
- Fortune 500
- Private Equity
- Asset Management
- Investment
- Finance
website: https://www.kkr.com
---
