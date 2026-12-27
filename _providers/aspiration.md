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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/aspiration/security/aspiration-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aspiration-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/aspiration/llms/aspiration-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aspiration-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.greenfi.com/
- group: company
  title: ''
  type: Blog
  url: https://www.greenfi.com/resources
- group: operate
  title: ''
  type: Support
  url: https://www.greenfi.com/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://my.greenfi.com/faq/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.greenfi.com/fees
- group: start
  title: ''
  type: SignUp
  url: https://my.greenfi.com/register/
- group: start
  title: ''
  type: Login
  url: https://my.greenfi.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.greenfi.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.greenfi.com/2024-privacy-policy
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/aspiration_stock/
coverage:
  checked: '2026-08-06'
  detail: GreenFi ships only consumer banking apps — its 178-URL sitemap contains no developer, API or integration page, and api.greenfi.com answers a bare "{}" at the root while returning 403 for /openapi.json, /graphql and every /.well-known/ path.
  evidence:
  - status: 200
    url: https://www.greenfi.com/sitemap.xml
  - status: 403
    url: https://api.greenfi.com/openapi.json
  - status: 403
    url: https://www.greenfi.com/.well-known/agent-card.json
  - status: 403
    url: https://www.greenfi.com/llms.txt
  - status: 0
    url: https://developer.greenfi.com/
  reason: no-developer-program
  state: none
created: '2026-08-06'
description: GreenFi is a climate-focused consumer financial technology company — the rebranded continuation of Aspiration's consumer banking arm. It offers a combined checking and savings account, high-yield savings with goal-based "Savings Pods", a debit card, a GreenFi Plus subscription tier, investing through its Redwood fund, and a cash-back Marketplace of sustainable brands, alongside impact programs such as Plant Your Change, tree planting and carbon offsetting. GreenFi is a financial technology company, not a bank; banking services and the debit card are provided by Coastal Community Bank, Member FDIC. Aspiration spun its consumer unit out in 2024 to Mission Financial Partners, LLC, which rebranded it GreenFi in April 2025; Coastal Financial Corporation acquired the GreenFi brand in January 2026. It is a separate company from Aspiration Partners, Inc., the enterprise carbon business that entered Chapter 11. GreenFi ships iOS, Android and web applications to end users and publishes
  no public developer program, API reference, or machine-readable specification.
image: https://marketing.greenfi.com/images/favicons/favicon-128x128.png
layout: provider
modified: '2026-08-06'
name: GreenFi
nav: Providers
network: true
overview: 'GreenFi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Banking, Financial Services, Fintech, and Consumer Banking.


  GreenFi''s developer surface includes engineering blog, support, pricing, signup flow, and 8 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 20.4
      score: 8.7
      weight: 0.15
    base: 14.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.43
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aspiration/aspiration-2026-08-07T161803.png
security:
- kind: domain-security
  name: GreenFi Domain Security
  slug: aspiration-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aspiration
tags:
- Company
- Banking
- Financial Services
- Fintech
- Consumer Banking
- Savings
- Investing
- Sustainability
- Climate
- Marketplace
website: https://www.greenfi.com/
---
