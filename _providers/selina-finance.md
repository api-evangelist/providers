---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
api_count: 1
apis:
- description: Selina Finance's embedded finance page offers "seamless APIs and integrations" with "multiple integration options, tailored to your technology stack" for brokers, advisers and embedded finance partner
  name: Selina Finance Partner Integrations API
  slug: selina-finance-partner-integrations-api
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/selina-finance/hosts/selina-finance-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/selina-finance-hosts.yml
- group: other
  href: https://artifacts.apis.io/selina-finance/vendors/selina-finance-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/selina-finance-vendors.yml
- group: auth
  href: https://artifacts.apis.io/selina-finance/security/selina-finance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/selina-finance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.selinafinance.co.uk/
- group: company
  title: ''
  type: Blog
  url: https://www.selinafinance.co.uk/resources/blog
- group: operate
  title: ''
  type: Support
  url: https://www.selinafinance.co.uk/resources/help-and-support
- group: operate
  title: ''
  type: Contact
  url: https://www.selinafinance.co.uk/resources/contact-us
- group: company
  title: ''
  type: About
  url: https://www.selinafinance.co.uk/company/about-us
- group: company
  title: ''
  type: Partners
  url: https://www.selinafinance.co.uk/partners/embedded-finance
- group: start
  title: ''
  type: Login
  url: https://www.selinafinance.co.uk/log-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.selinafinance.co.uk/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.selinafinance.co.uk/legal/privacy-policy
coverage:
  checked: '2026-12-24'
  detail: Selina Finance's embedded-finance page advertises partner APIs but routes access through an Integrations-team contact form, and the Swagger docs on the observed api.selinafinance.co.uk host (/docs -> /apidoc/swagger) return 401.
  evidence:
  - status: 200
    url: https://www.selinafinance.co.uk/partners/embedded-finance
  - status: 401
    url: https://api.selinafinance.co.uk/docs
  reason: sales-gate
  state: gated
created: '2026-12-21'
description: 'Selina Finance Limited is a UK lender, authorised and regulated by the Financial Conduct Authority (FRN 820183) and registered in England and Wales (11497606), offering secured borrowing to homeowners: the Selina HELOC (Home Equity Line of Credit), which it describes as first to the UK market, and the Selina Homeowner Loan, a second charge secured loan. It also works with brokers, advisers and embedded finance partners, offering multiple integration options for partners who want to give clients access to its products. Headquartered in London.'
image: https://cdn.prod.website-files.com/66e3e37f8323d280b5b65fe1/6b070f96530c128d07bd852f_SelinaFinance-logo-090B2A.svg
layout: provider
modified: '2026-12-24'
name: Selina Finance
nav: Providers
network: true
overview: 'Selina Finance is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Lending, Secured Loans, and HELOC.


  Selina Finance''s developer surface includes engineering blog, support, and 10 more developer resources.'
plans:
- name: Selina Finance Plans Pricing
  plan_count: 0
  slug: selina-finance-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Selina Finance Rate Limits
  slug: selina-finance-rate-limits
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 14.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.85
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Selina Finance Domain Security
  slug: selina-finance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: selina-finance
tags:
- Company
- Financial Services
- Lending
- Secured Loans
- HELOC
- Fintech
- Embedded Finance
- United Kingdom
website: https://www.selinafinance.co.uk/
---
