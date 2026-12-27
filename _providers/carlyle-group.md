---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    consent_identity: signal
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Carlyle Direct Lending operates a dedicated investor portal for clients of Carlyle's direct lending funds and BDC vehicles. The portal supports modern web browsers and is used for reporting, distribut
  name: Carlyle Direct Lending Investor Portal
  slug: direct-lending-portal
- description: The Carlyle Global Portfolio Solutions Portal (resources.carlyle.com) is the secure workspace used by Carlyle's portfolio operations team, portfolio company executives, and advisors to share tools, te
  name: Carlyle Global Portfolio Solutions Portal
  slug: global-portfolio-solutions
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/carlyle-group/plans/carlyle-group-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/carlyle-group-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/carlyle-group/rate-limits/carlyle-group-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/carlyle-group-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/carlyle-group/finops/carlyle-group-finops.yml
  title: ''
  type: FinOps
  url: finops/carlyle-group-finops.yml
- group: auth
  href: https://artifacts.apis.io/carlyle-group/security/carlyle-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carlyle-group-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.carlyle.com/
- group: company
  title: ''
  type: Investor Relations
  url: https://ir.carlyle.com/
- group: company
  title: ''
  type: Public Investors
  url: https://ir.carlyle.com/
- group: other
  title: ''
  type: LP Connect
  url: https://lpconnect.carlyle.com
- group: start
  title: ''
  type: Direct Lending Portal
  url: https://directlending.carlyle.com
- group: start
  title: ''
  type: Global Portfolio Solutions Portal
  url: https://resources.carlyle.com/carlyle/login
- group: other
  title: ''
  type: AlpInvest
  url: https://www.carlylealpinvest.com/
- group: start
  title: ''
  type: Login
  url: https://www.carlyle.com/user/login
- group: company
  title: ''
  type: About
  url: https://www.carlyle.com/about-carlyle
- group: company
  title: ''
  type: Careers
  url: https://www.carlyle.com/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.carlyle.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.carlyle.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.carlyle.com/terms-of-use
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/the-carlyle-group
- group: other
  title: ''
  type: X
  url: https://x.com/OneCarlyle
created: '2026-03-23'
description: 'The Carlyle Group (NASDAQ: CG) is a global investment firm that deploys private capital across Global Private Equity, Global Credit, Global Investment Solutions (AlpInvest), and carveouts such as Carlyle Direct Lending. Carlyle does not publish a public developer API. Institutional LPs, co-investors, and portfolio companies interact with the firm through a set of private, authentication-gated portals: LP Connect for fund investors, Carlyle Direct Lending''s portal for direct lending clients, the Carlyle Global Portfolio Solutions (resources.carlyle.com) portal, and brand experiences such as Carlyle & Co. Integrations with fund administrators, custodians, and placement agents run through bespoke secure file exchange and vendor-managed APIs.'
finops:
- has_sources: true
  method: generated
  name: The Carlyle Group Finops
  primary_unit: ''
  service_category: Investor Portal / Institutional Relationship
  slug: carlyle-group-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/carlyle-group.png
layout: provider
modified: '2026-07-25'
name: The Carlyle Group
nav: Providers
network: true
overview: The Carlyle Group is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Alternative Assets, Asset Management, Direct Lending, Global Credit, and Investment Firm.
plans:
- name: The Carlyle Group Plans Pricing
  plan_count: 1
  slug: carlyle-group-plans-pricing
press:
- date: ''
  title: Brave New World AI and its Downstream Implications
  url: https://www.carlyle.com/global-insights/research/brave-new-world-ai-and-its-downstream-implications
- date: ''
  title: 'Melvine''s AI Analysis # 52 - 🚀 -"AI Revolution at Carlyle'
  url: https://www.linkedin.com/pulse/ai-revolution-carlyle-transforming-private-equity-insight-manchau-isyke
- date: ''
  title: How AI Helps The Carlyle Group Make Better Investment ...
  url: https://www.sesamm.com/blog/alternative-data-help-teams-make-better-choices
- date: ''
  title: 2024 Appian Innovation Award Winners Demonstrate ...
  url: https://www.prnewswire.com/apac/news-releases/2024-appian-innovation-award-winners-demonstrate-significant-business-results-with-next-gen-ai-process-automation-302119455.html
- date: ''
  title: Carlyle Agrees to Acquire Adastra
  url: https://www.carlyle.com/media-room/news-release-archive/carlyle-agrees-acquire-adastra
random_paper: 30
rate_limits:
- limit_count: 1
  name: The Carlyle Group Rate Limits
  slug: carlyle-group-rate-limits
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.63
  coverage:
    artifact_dirs: 10
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 11.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/carlyle-group/carlyle-group-2026-06-20T174007.png
security:
- kind: domain-security
  name: The Carlyle Group Domain Security
  slug: carlyle-group-domain-security
  summary_line: TLSv1.3 · DMARC
slug: carlyle-group
tags:
- Alternative Assets
- Asset Management
- Direct Lending
- Global Credit
- Investment Firm
- Investor Portal
- Limited Partners
- Private Credit
- Private Equity
- Real Assets
- Fortune 1000
website: https://www.carlyle.com/
---
