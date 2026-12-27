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
  href: https://artifacts.apis.io/ticket-wallet/plans/ticket-wallet-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ticket-wallet-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/ticket-wallet/llms/ticket-wallet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ticket-wallet-llms.txt
- group: other
  href: https://artifacts.apis.io/ticket-wallet/hosts/ticket-wallet-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ticket-wallet-hosts.yml
- group: build
  href: https://artifacts.apis.io/ticket-wallet/integrations/ticket-wallet-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ticket-wallet-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ticket-wallet/vendors/ticket-wallet-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ticket-wallet-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ticket-wallet/security/ticket-wallet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ticket-wallet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ticketwallet.com
- group: company
  title: ''
  type: Blog
  url: https://ticketwallet.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://ticketwallet.com/sell-tickets
- group: operate
  title: ''
  type: Support
  url: https://ticketwallet.com/faqs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ticketwallet.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ticketwallet.com/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://ticketwallet.com/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://ticketwallet.com/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ticket-wallet
- group: other
  title: ''
  type: X
  url: https://x.com/onticketwallet
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.ticketwallet.com
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Ticket Wallet (Ticket Wallet, Inc., a Y Combinator company) is an AI-powered marketplace for buying and selling live-event tickets. Sellers, season-ticket holders and brokers get AI pricing and repricing, automated distribution of listings across major resale marketplaces such as Ticketmaster, SeatGeek, StubHub and Vivid Seats, automated ticket transfer and fast payouts for a flat commission per sale, while buyers get all-in prices with no buyer fees, an Ask AI seat finder and a buyer guarantee. It publishes no public developer API; its /api/ routes are private application endpoints.
image: https://images.ticketwallet.com/assets/tw_preview.png
layout: provider
modified: '2026-12-24'
name: Ticket Wallet
nav: Providers
network: true
overview: 'Ticket Wallet is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ticketing, Live Events, Marketplace, and Resale.


  Ticket Wallet''s developer surface includes engineering blog, pricing, support, and 13 more developer resources.'
plans:
- name: Ticket Wallet Plans Pricing
  plan_count: 2
  slug: ticket-wallet-plans-pricing
random_paper: 18
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    base: 15.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.58
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ticket Wallet Domain Security
  slug: ticket-wallet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ticket-wallet
tags:
- Company
- Ticketing
- Live Events
- Marketplace
- Resale
- Artificial Intelligence
- Pricing
- Sports
website: https://ticketwallet.com
---
