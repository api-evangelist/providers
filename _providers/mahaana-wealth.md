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
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/mahaana-wealth/hosts/mahaana-wealth-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mahaana-wealth-hosts.yml
- group: other
  href: https://artifacts.apis.io/mahaana-wealth/vendors/mahaana-wealth-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mahaana-wealth-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mahaana-wealth/security/mahaana-wealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mahaana-wealth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mahaana.com/
- group: company
  title: ''
  type: About
  url: https://www.mahaana.com/about-mahaana
- group: operate
  title: ''
  type: Support
  url: https://www.mahaana.com/contact-us
- group: operate
  title: ''
  type: FAQ
  url: https://www.mahaana.com/faqs
- group: company
  title: ''
  type: Blog
  url: https://www.mahaana.com/investor-education
- group: company
  title: ''
  type: Careers
  url: https://www.mahaana.com/careers
- group: start
  title: ''
  type: SignUp
  url: https://portal.mahaana.com/auth/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mahaana.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mahaana.com/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://www.mahaana.com/security
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mahaana/
coverage:
  checked: '2026-12-23'
  detail: Mahaana's site (www.mahaana.com) and its investor portal (portal.mahaana.com, a JS app rendering 0 text chars) link no developer portal, API docs or spec, and no OpenAPI/GraphQL/MCP/AsyncAPI was found on mahaana.com, www, portal or api.mahaana.com; it is a consumer investment app with no public API program.
  evidence:
  - status: 200
    url: https://www.mahaana.com/
  - status: 404
    url: https://www.mahaana.com/developers
  - status: 200
    url: https://portal.mahaana.com/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Mahaana Wealth (legal entity Mahaana Wealth Limited, brand Mahaana) is Pakistan's first licensed digital wealth management platform, licensed by the SECP as an Asset Management Company and Investment Advisor. It offers diversified, Shariah-compliant investment portfolios tailored to each investor's goals and risk profile, including Islamic cash, income and retirement funds, an Islamic index ETF listed on the PSX, gold and savings products, with online account opening through its web and mobile portal. Backed by Y Combinator.
image: https://cdn.prod.website-files.com/647f1d0084dd393f468d58a6/69560c7380b79215389cad8b_graph%20image.png
layout: provider
modified: '2026-12-23'
name: Mahaana Wealth
nav: Providers
network: true
overview: 'Mahaana Wealth is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wealth Management, Investing, Fintech, and Islamic Finance.


  Mahaana Wealth''s developer surface includes support, FAQ, engineering blog, signup flow, and 10 more developer resources.'
plans:
- name: Mahaana Wealth Plans Pricing
  plan_count: 0
  slug: mahaana-wealth-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Mahaana Wealth Rate Limits
  slug: mahaana-wealth-rate-limits
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 13.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.01
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 9.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mahaana Wealth Domain Security
  slug: mahaana-wealth-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mahaana-wealth
tags:
- Company
- Wealth Management
- Investing
- Fintech
- Islamic Finance
- Asset Management
- Pakistan
website: https://www.mahaana.com/
---
