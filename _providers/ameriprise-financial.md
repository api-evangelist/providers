---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - finops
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
- description: Ameriprise Financial is a diversified financial services company providing financial planning, products, and services including wealth management, asset management, insurance, and annuities. The compa
  name: Ameriprise Financial Website
  slug: website
artifact_total: 25
collections:
- collection_type: open
  name: Ameriprise Financial API
  slug: open-ameriprise
common:
- group: commercial
  href: https://artifacts.apis.io/ameriprise-financial/plans/ameriprise-financial-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ameriprise-financial-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ameriprise-financial/rate-limits/ameriprise-financial-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ameriprise-financial-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ameriprise-financial/finops/ameriprise-financial-finops.yml
  title: ''
  type: FinOps
  url: finops/ameriprise-financial-finops.yml
- group: auth
  href: https://artifacts.apis.io/ameriprise-financial/security/ameriprise-financial-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ameriprise-financial-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ameriprise.com
- group: agent
  href: https://artifacts.apis.io/ameriprise-financial/llms/ameriprise-financial-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ameriprise-financial-llms.txt
- group: start
  title: ''
  type: Login
  url: https://www.ameriprise.com/client-login
- group: commercial
  title: ''
  type: Legal
  url: https://www.ameriprise.com/legal/disclosures
- group: company
  title: ''
  type: Blog
  url: https://www.ameriprise.com/financial-goals-priorities
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ameriprise.com/privacy-security-fraud/internet-privacy-statement
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ameriprise.com/legal/website-rules
- group: operate
  title: ''
  type: Support
  url: https://www.ameriprise.com/customer-service/contact
- group: other
  title: ''
  type: X
  url: https://twitter.com/Ameriprise
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ameriprise-financial
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/ameriprise
- group: commercial
  href: https://artifacts.apis.io/ameriprise-financial/terms/ameriprise-financial-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ameriprise-financial-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ameriprise-financial/privacy/ameriprise-financial-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ameriprise-financial-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ameriprise-financial/eligibility/ameriprise-financial-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ameriprise-financial-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ameriprise-financial/data-license/ameriprise-financial-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ameriprise-financial-data-license.yml
coverage:
  checked: '2026-09-02'
  detail: Ameriprise Financial serves a real /llms.txt (HTTP 200) that indexes its entire public site, and that index contains no developer, API, integration or partner section at all; every candidate developer host (developer., api., apis., developers., dev., partner..ameriprise.com) fails to resolve in DNS, and /openapi.json, /swagger.json, /api-docs, /graphql and /mcp all 404 on www.ameriprise.com — the company ships client software only, not a developer program.
  evidence:
  - status: 200
    url: https://www.ameriprise.com/llms.txt
  - status: 404
    url: https://www.ameriprise.com/openapi.json
  - status: 404
    url: https://www.ameriprise.com/graphql
  - status: 404
    url: https://www.ameriprise.com/.well-known/agent-card.json
  - status: DNS does not resolve
    url: https://developer.ameriprise.com/
  reason: no-developer-program
  state: none
created: '2024-01-01'
description: Get financial planning advice and retirement investment advice from Ameriprise financial advisors at ameriprise.com. Ameriprise Financial is a diversified financial services company offering comprehensive financial planning, wealth management, retirement planning, investment management, insurance, and annuities through a nationwide network of financial advisors.
features:
- description: Comprehensive goal-based financial planning services covering all life stages with personalized advice from certified financial advisors.
  name: Financial Planning
- description: Customized investment strategies and portfolio management tailored to individual financial goals and risk tolerance.
  name: Wealth Management
- description: Holistic retirement planning including 401(k), IRA, Roth IRA, Social Security optimization, income planning, and withdrawal strategies.
  name: Retirement Planning
- description: Life insurance, disability insurance, long-term care insurance, and annuities to protect financial security.
  name: Insurance Products
- description: Variable annuities, fixed annuities, and indexed annuities for guaranteed retirement income streams.
  name: Annuities
- description: Actively managed and passively managed investment portfolios including mutual funds, ETFs, and separately managed accounts.
  name: Investment Management
- description: Secure online and mobile account management tools rated 4.8/5 stars, enabling collaboration with advisors anytime, anywhere.
  name: Digital Account Access
- description: College savings planning through 529 plans and other education funding strategies.
  name: Education Planning
- description: Tax-efficient investment strategies integrated with overall financial planning to minimize tax liability.
  name: Tax Planning
- description: Legacy planning services to help clients transfer wealth efficiently to future generations.
  name: Estate Planning
finops:
- has_sources: true
  method: searched
  name: Ameriprise Financial Finops
  primary_unit: ''
  service_category: Financial Services
  slug: ameriprise-financial-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ameriprise-financial.png
integrations:
- description: Third-party account aggregation through Plaid enables external financial apps to access Ameriprise account data with client consent.
  name: Plaid
- description: Integration with Ameriprise's nationwide network of over 10,000 financial advisors for personalized planning services.
  name: Financial Advisor Network
layout: provider
modified: '2026-09-02'
name: Ameriprise Financial
nav: Providers
network: true
overview: 'Ameriprise Financial publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Planning, Wealth Management, Retirement, Insurance, and Annuities.


  Ameriprise Financial''s developer surface includes legal docs, engineering blog, support, YouTube channel, and 15 more developer resources.'
plans:
- name: Ameriprise Financial Plans Pricing
  plan_count: 0
  slug: ameriprise-financial-plans-pricing
press:
- date: ''
  title: LPL, Ameriprise wade into AI applications for advisors
  url: https://www.investmentnews.com/fintech/lpl-ameriprise-wade-into-ai-applications-for-advisors/240737
- date: ''
  title: The State of AI Ahead of NVIDIA's Earnings Report This ...
  url: https://www.ameriprise.com/newsroom/commentary/the-state-of-ai-ahead-of-nvidias-earnings-report-this-week
- date: ''
  title: Wait. Did someone just call the cops to break up the AI party?
  url: https://www.ameriprise.com/financial-news-research/insights/break-up-the-ai-party
- date: ''
  title: Artificial intelligence and your financial life
  url: https://www.ameriprise.com/financial-goals-priorities/personal-finance/ai-and-your-financial-life
- date: ''
  title: 'AI stocks: Boom or bust? Ameriprise Chief Market Strategist ...'
  url: https://www.instagram.com/reel/DSkc7-Dkgq0/
random_paper: 11
rate_limits:
- limit_count: 0
  name: Ameriprise Financial Rate Limits
  slug: ameriprise-financial-rate-limits
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 16.6
      score: 9.7
      weight: 0.15
    base: 15.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.88
  coverage:
    artifact_dirs: 19
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 14.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/ameriprise-financial/ameriprise-financial-2026-06-20T171926.png
security:
- kind: domain-security
  name: Ameriprise Financial Domain Security
  slug: ameriprise-financial-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ameriprise Financial Vulnerability Disclosure
  slug: ameriprise-financial-vulnerability-disclosure
  summary_line: Hackerone
slug: ameriprise-financial
tags:
- Financial Planning
- Wealth Management
- Retirement
- Insurance
- Annuities
- Investment Management
- Financial Services
- Fortune 500
use_cases:
- description: Plan sustainable retirement income from investments, Social Security, annuities, and other sources to last throughout retirement.
  name: Retirement Income Planning
- description: Save and invest for education expenses using 529 plans and other tax-advantaged accounts.
  name: College Savings
- description: Build long-term wealth through diversified investment portfolios managed by professional advisors.
  name: Wealth Accumulation
- description: Protect family and assets with appropriate life, disability, and long-term care insurance coverage.
  name: Insurance Protection
- description: Structure assets and beneficiary designations to efficiently transfer wealth to heirs and charitable causes.
  name: Estate and Legacy Planning
- description: Implement tax-efficient investment strategies including tax-loss harvesting, asset location, and Roth conversions.
  name: Tax Optimization
website: https://www.ameriprise.com
---
