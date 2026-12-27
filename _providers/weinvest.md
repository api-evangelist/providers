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
- description: Modular WeInvest API suite covering front-, middle- and back-office wealth capabilities - KYC and onboarding, risk assessment, goal-based and thematic investing, investment proposals, order management
  name: WeInvest DigitalWealth APIs
  slug: digitalwealth-apis
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/weinvest/hosts/weinvest-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/weinvest-hosts.yml
- group: other
  href: https://artifacts.apis.io/weinvest/vendors/weinvest-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/weinvest-vendors.yml
- group: auth
  href: https://artifacts.apis.io/weinvest/security/weinvest-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/weinvest-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.weinvest.net/
- group: other
  title: DigitalWealth APIs
  type: APIProduct
  url: https://www.weinvest.net/APIEngine.html
- group: company
  title: ''
  type: About
  url: https://www.weinvest.net/aboutus.html
- group: operate
  title: ''
  type: Support
  url: https://www.weinvest.net/contact.html
- group: company
  title: ''
  type: Press
  url: https://www.weinvest.net/media.html
- group: company
  title: ''
  type: Careers
  url: https://www.weinvest.net/careers.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://weinvest.net/privacy-policy.html
- group: company
  title: ''
  type: LinkedIn
  url: https://in.linkedin.com/company/weinvest-sg
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/WeInvestNet
coverage:
  checked: '2026-12-25'
  detail: WeInvest's DigitalWealth APIs page (www.weinvest.net/APIEngine.html) lists the API capability families but links no reference, base URL or contract - its "Get started now" call to action has no link and the site routes enquiries to its contact page; api./developer./docs.weinvest.net do not resolve in DNS and no spec was found on www.weinvest.net or weinvest.net.
  evidence:
  - status: 200
    url: https://www.weinvest.net/APIEngine.html
  - status: 200
    url: https://www.weinvest.net/contact.html
  reason: sales-gate
  state: gated
created: '2026-12-25'
description: WeInvest (operated by Planar Investments Pte Ltd, headquartered in Singapore since 2015) is a digital wealth management platform-as-a-service and systematic quant asset manager serving banks, brokers, private banks and wealth managers across Asia and the Middle East. It offers robo-advisory and algorithmic portfolios, a white-label multi-tenant wealth platform, and a modular DigitalWealth API suite covering front-, middle- and back-office capabilities such as KYC and onboarding, goal-based investing, order management, portfolio management, settlements and market data.
image: https://weinvest.net/images/logo-icon.png
layout: provider
modified: '2026-12-25'
name: Weinvest
nav: Providers
network: true
overview: 'Weinvest is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wealth Management, Robo-Advisory, Fintech, and Investing.


  Weinvest''s developer surface includes support and 11 more developer resources.'
plans:
- name: Weinvest Plans Pricing
  plan_count: 0
  slug: weinvest-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Weinvest Rate Limits
  slug: weinvest-rate-limits
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 10.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.85
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 58.9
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
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Weinvest Domain Security
  slug: weinvest-domain-security
  summary_line: TLSv1.3 · DMARC
slug: weinvest
tags:
- Company
- Wealth Management
- Robo-Advisory
- Fintech
- Investing
- Asset Management
- White Label
- Singapore
website: https://www.weinvest.net/
---
