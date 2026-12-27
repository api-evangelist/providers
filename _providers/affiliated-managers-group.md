---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Open access
  onboarding: open
  pricing: enterprise
  public: true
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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    reversibility_documented: documented
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.7
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: Digital platform providing financial advisors and their clients access to independent investment managers with differentiated investment solutions. Offers access to mutual funds, separately managed ac
  name: AMG Wealth Platform
  slug: affiliated-managers-group-wealth-platform
- description: Investor relations platform providing shareholders, analysts, and institutional investors access to AMG's financial performance data, earnings releases, SEC filings, governance documents, and corporat
  name: AMG Investor Relations
  provenance: unpublished
  slug: affiliated-managers-group-investor-relations
- description: 'The public WordPress REST API (wp-json) of the Affiliated Managers Group website at wealth.amg.com: the route index of the site''s content management system, catalogued as one site surface rather than '
  name: Affiliated Managers Group Website (WordPress REST)
  slug: wealth-amg-com-website-wordpress-rest
- description: 'The public WordPress REST API (wp-json) of the Affiliated Managers Group website at www.amg.com: the route index of the site''s content management system, catalogued as one site surface rather than as '
  name: Affiliated Managers Group Website (WordPress REST)
  slug: amg-com-website-wordpress-rest
artifact_total: 28
common:
- group: auth
  href: https://artifacts.apis.io/affiliated-managers-group/security/affiliated-managers-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/affiliated-managers-group-domain-security.yml
- group: design
  href: https://artifacts.apis.io/affiliated-managers-group/conformance/affiliated-managers-group-conformance.yml
  title: ''
  type: Conformance
  url: conformance/affiliated-managers-group-conformance.yml
- group: auth
  href: https://artifacts.apis.io/affiliated-managers-group/authentication/affiliated-managers-group-authentication.yml
  title: ''
  type: Authentication
  url: authentication/affiliated-managers-group-authentication.yml
- group: design
  href: https://artifacts.apis.io/affiliated-managers-group/conventions/affiliated-managers-group-conventions.yml
  title: ''
  type: Conventions
  url: conventions/affiliated-managers-group-conventions.yml
- group: design
  href: https://artifacts.apis.io/affiliated-managers-group/errors/affiliated-managers-group-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/affiliated-managers-group-problem-types.yml
- group: design
  href: https://artifacts.apis.io/affiliated-managers-group/data-model/affiliated-managers-group-data-model.yml
  title: ''
  type: DataModel
  url: data-model/affiliated-managers-group-data-model.yml
- group: design
  href: https://artifacts.apis.io/affiliated-managers-group/lifecycle/affiliated-managers-group-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/affiliated-managers-group-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/affiliated-managers-group/llms/affiliated-managers-group-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/affiliated-managers-group-llms.txt
- group: agent
  href: https://artifacts.apis.io/affiliated-managers-group/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/affiliated-managers-group/packages/affiliated-managers-group-packages.yml
  title: ''
  type: Packages
  url: packages/affiliated-managers-group-packages.yml
- group: design
  href: https://artifacts.apis.io/affiliated-managers-group/vocabulary/affiliated-managers-group-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/affiliated-managers-group-vocabulary.yaml
- group: commercial
  href: https://artifacts.apis.io/affiliated-managers-group/plans/affiliated-managers-group-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/affiliated-managers-group-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/affiliated-managers-group/rate-limits/affiliated-managers-group-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/affiliated-managers-group-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/affiliated-managers-group/finops/affiliated-managers-group-finops.yml
  title: ''
  type: FinOps
  url: finops/affiliated-managers-group-finops.yml
- group: operate
  title: ''
  type: Support
  url: https://www.amg.com/contact-us/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/affiliated-managers-group
- group: company
  title: ''
  type: Website
  url: https://www.amg.com
- group: start
  title: ''
  type: Portal
  url: https://wealth.amg.com
- group: start
  title: ''
  type: Login
  url: https://wealth.amg.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.amg.com/privacy-notices/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.amg.com/terms-and-conditions/
- group: operate
  title: ''
  type: Support
  url: https://wealth.amg.com/contactus/
- group: commercial
  href: https://artifacts.apis.io/affiliated-managers-group/terms/affiliated-managers-group-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/affiliated-managers-group-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/affiliated-managers-group/privacy/affiliated-managers-group-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/affiliated-managers-group-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/affiliated-managers-group/eligibility/affiliated-managers-group-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/affiliated-managers-group-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/affiliated-managers-group/data-license/affiliated-managers-group-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/affiliated-managers-group-data-license.yml
created: '2026-04-19'
description: Affiliated Managers Group (AMG) is a global asset management company that partners with outstanding independent investment management firms. With approximately $813 billion in assets under management across roughly 40 affiliate firms and 500+ investment strategies, AMG provides capital, distribution, and operational support while preserving each affiliate's investment autonomy. AMG operates a Wealth Platform for financial advisors and an Institutional Platform for global institutional investors, offering mutual funds, separately managed accounts, and alternative investment strategies.
features:
- description: Partners with independent investment managers while preserving their autonomy and investment culture.
  name: Affiliate Partnership Model
- description: Access to 500+ investment strategies across equity, fixed income, alternative, and sustainability-focused asset classes.
  name: Multi-Asset Investment Strategies
- description: Exclusive access to customized investment strategies through separately managed accounts for wealth clients.
  name: Separately Managed Accounts
- description: Global distribution platform extending affiliate reach to institutional investors in key markets worldwide.
  name: Global Institutional Distribution
- description: Wealth platform providing financial advisors curated access to independent manager strategies and client account tools.
  name: Financial Advisor Platform
- description: Comprehensive investor relations platform with financial data, SEC filings, and earnings information for public shareholders.
  name: Investor Relations Portal
finops:
- has_sources: true
  method: generated
  name: Affiliated Managers Group Finops
  primary_unit: ''
  service_category: Investment Management
  slug: affiliated-managers-group-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/affiliated-managers-group.png
integrations:
- description: Network of ~40 independent boutique investment managers including Yacktman, Tweedy Browne, and other established firms.
  name: AMG Affiliate Network
- description: Private markets investment vehicle providing access to private equity strategies through an AMG-sponsored fund.
  name: AMG Pantheon Fund
- description: AMG is publicly traded on the New York Stock Exchange under the ticker symbol AMG.
  name: NYSE
- description: Integration with broker-dealer and RIA custodial platforms for seamless separately managed account delivery.
  name: Financial Advisor Platforms
- description: Relationships with institutional investment consultants facilitating mandate sourcing for affiliate managers.
  name: Institutional Consultant Networks
layout: provider
modified: '2026-08-30'
name: Affiliated Managers Group
nav: Providers
network: true
overview: 'Affiliated Managers Group publishes 4 API contracts indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Asset Management, Investment Management, Financial Services, Wealth Management, and Institutional Investing.


  The Affiliated Managers Group catalog on APIs.io includes 1 Spectral governance ruleset.


  Affiliated Managers Group''s developer surface includes authentication, support, developer portal, and 23 more developer resources.'
plans:
- name: Affiliated Managers Group Plans Pricing
  plan_count: 1
  slug: affiliated-managers-group-plans-pricing
press:
- date: ''
  title: AMG 2026 proxy details board, pay and auditors
  url: https://www.stocktitan.net/sec-filings/AMG/def-14a-affiliated-managers-group-inc-definitive-proxy-statement-43ab713fa48d.html
- date: ''
  title: A Look at Affiliated Managers Group (AMG) Valuation After ...
  url: https://finance.yahoo.com/news/look-affiliated-managers-group-amg-021044341.html
- date: ''
  title: 2023 Annual Report - Investor Relations
  url: https://ir.amg.com/static-files/2dab9faa-964c-4998-bb0b-6ce967ae754a
- date: ''
  title: AMG and Parnassus Investments Announce Partnership
  url: https://www.parnassus.com/updates/article/amg_and_parnassus_investments_announce_partnership
- date: ''
  title: AFFILIATED MANAGERS GROUP, INC. - Investor Relations
  url: https://ir.amg.com/static-files/8a2c2594-42c3-4f8f-95dd-222c6272344c
random_paper: 6
rate_limits:
- limit_count: 0
  name: Affiliated Managers Group Rate Limits
  slug: affiliated-managers-group-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Affiliated Managers Group API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: affiliated-managers-group-rules
score:
  band: thin
  composite: 28.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.81
  coverage:
    artifact_dirs: 30
    catalog_earned: 47.0
    catalog_earned_first_party: 8.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 27.3
    contract_quality: 2.0
    developer_ergonomics: 36.6
    discoverability: 60.7
    operational_transparency: 0.0
  previous_composite: 28.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/affiliated-managers-group/affiliated-managers-group-2026-06-20T165600.png
security:
- kind: authentication
  name: Affiliated Managers Group Authentication
  slug: affiliated-managers-group-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Affiliated Managers Group Domain Security
  slug: affiliated-managers-group-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: amg-lookup-fund
  slug: affiliated-managers-group-lookup-fund
  url: https://artifacts.apis.io/affiliated-managers-group/skills/affiliated-managers-group-lookup-fund.md
slug: affiliated-managers-group
tags:
- Asset Management
- Investment Management
- Financial Services
- Wealth Management
- Institutional Investing
- Fortune 1000
use_cases:
- description: Boutique investment firms partner with AMG to receive growth capital while maintaining investment independence.
  name: Independent Manager Capital Partnerships
- description: Financial advisors use AMG Wealth Platform to access differentiated investment strategies for client portfolios.
  name: Financial Advisor Diversification
- description: Institutional investors access AMG's affiliate network for specialized investment mandates across asset classes.
  name: Institutional Mandate Sourcing
- description: Wealth clients access alternative investment strategies including hedge funds and private markets through AMG affiliates.
  name: Alternative Investment Access
- description: Investors access sustainability-focused strategies from AMG affiliate managers across multiple asset classes.
  name: ESG and Sustainable Investing
- description: NYSE shareholders and analysts track AMG's financial performance and governance through the investor relations portal.
  name: Public Shareholder Engagement
website: https://www.amg.com
---
