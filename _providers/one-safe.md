---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
- group: commercial
  href: https://artifacts.apis.io/one-safe/plans/one-safe-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/one-safe-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/one-safe/llms/one-safe-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/one-safe-llms.txt
- group: other
  href: https://artifacts.apis.io/one-safe/hosts/one-safe-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/one-safe-hosts.yml
- group: build
  href: https://artifacts.apis.io/one-safe/integrations/one-safe-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/one-safe-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/one-safe/vendors/one-safe-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/one-safe-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.onesafe.io/
- group: auth
  href: https://artifacts.apis.io/one-safe/security/one-safe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/one-safe-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.onesafe.io/
- group: company
  title: ''
  type: Blog
  url: https://www.onesafe.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.onesafe.io/pricing
- group: operate
  title: ''
  type: HelpCenter
  url: https://faq.onesafe.io/
- group: operate
  title: ''
  type: Support
  url: https://www.onesafe.io/faq
- group: operate
  title: ''
  type: StatusPage
  url: https://status.onesafe.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.onesafe.io/legal/onesafe-terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.onesafe.io/legal/onesafe-privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://app.onesafe.io/auth/signup
- group: start
  title: ''
  type: Login
  url: https://app.onesafe.io/auth/signin
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Onesafeio
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/onesafeio/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://docs.onesafe.io/legal/onesafe-privacy-policy
coverage:
  checked: '2026-12-23'
  detail: OneSafe runs a business-account web app (app.onesafe.io, with a dev.onesafe.io build of the same signup shell); docs.onesafe.io holds only legal agreements, faq.onesafe.io is a help center with no API, developer or integration articles, and no OpenAPI, GraphQL, MCP or agent card answered on any of its hosts.
  evidence:
  - status: 200
    url: https://www.onesafe.io/
  - status: 200
    url: https://docs.onesafe.io/llms.txt
  - status: 200
    url: https://faq.onesafe.io/sitemap.xml
  - status: 200
    url: https://dev.onesafe.io/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'OneSafe is a Las Vegas, Nevada based financial technology company (not a bank) that gives startups, Web3 companies and DAOs business accounts for holding and moving both fiat and stablecoins: ACH, domestic and SWIFT wires, local rails such as SEPA, PIX and SPEI, currency conversion, USDC and USDT deposits and withdrawals, invoicing and corporate cards, with banking services provided by partners such as Bridge. It publishes a help center, legal documentation and a status page, but no public developer API.'
image: https://www.onesafe.io/assets/og/5a3b83055e-onesafe-imagegraph.jpg
layout: provider
modified: '2026-12-23'
name: OneSafe
nav: Providers
network: true
overview: 'OneSafe is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Business Banking, Payments, and Stablecoins.


  OneSafe''s developer surface includes documentation, engineering blog, pricing, support, signup flow, and 15 more developer resources.'
plans:
- name: OneSafe Plans Pricing
  plan_count: 3
  slug: one-safe-plans-pricing
random_paper: 22
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.95
      facet: regulatory
      mean: 19.5
      score: 13.2
      weight: 0.15
    base: 23.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.05
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OneSafe Domain Security
  slug: one-safe-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: one-safe
tags:
- Company
- Fintech
- Business Banking
- Payments
- Stablecoins
- Cross-Border Payments
- Corporate Cards
- Web3
website: https://www.onesafe.io/
---
