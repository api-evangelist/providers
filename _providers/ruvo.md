---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/ruvo/plans/ruvo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ruvo-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/ruvo/llms/ruvo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ruvo-llms.txt
- group: agent
  href: https://artifacts.apis.io/ruvo/well-known/ruvo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ruvo-well-known.yml
- group: other
  href: https://artifacts.apis.io/ruvo/hosts/ruvo-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ruvo-hosts.yml
- group: build
  href: https://artifacts.apis.io/ruvo/integrations/ruvo-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ruvo-integration-edges.yml
- group: company
  title: ''
  type: Website
  url: https://ruvo.com/
- group: auth
  href: https://artifacts.apis.io/ruvo/security/ruvo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ruvo-domain-security.yml
- group: start
  title: ''
  type: Login
  url: https://my.ruvo.com
- group: commercial
  title: ''
  type: Pricing
  url: https://ruvo.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://ruvo.com/help
- group: company
  title: ''
  type: Blog
  url: https://ruvo.com/resources
- group: company
  title: ''
  type: Newsroom
  url: https://ruvo.com/press
- group: company
  title: ''
  type: About
  url: https://ruvo.com/about-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ruvo.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ruvo.com/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ruvohq/
- group: other
  title: ''
  type: X
  url: https://x.com/ruvoglobal_
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/ruvoglobal_/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://ruvo.com/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://ruvo.com/privacy
coverage:
  checked: '2026-12-23'
  detail: Ruvo is a consumer and business dollar-account app whose site, llms.txt and agent resource discovery document describe only the app and fees; ruvo.com/developers and ruvo.com/api return 404 and no API, docs or developer host is published.
  evidence:
  - status: 200
    url: https://ruvo.com/
  - status: 200
    url: https://ruvo.com/llms.txt
  - status: 404
    url: https://ruvo.com/developers
  - status: 404
    url: https://ruvo.com/api
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Ruvo (Ruvo Financial Inc., part of Cacao Financial Holdings Ltd; formerly Cacao / Cacaofi) is a Y Combinator-backed global US-dollar account app for people and companies in Brazil. Customers receive US dollars by ACH, wire or RTP, hold non-custodial digital dollars (USDC/USDT), convert to and from reais via Pix, send money to US and international accounts, and spend with the Ruvo card, with regulated activity performed by licensed infrastructure partners. Ruvo publishes no public developer API; its machine-readable surface is an llms.txt for AI assistants and an agent resource discovery document.
image: https://ruvo.com/apple-touch-icon.png
layout: provider
modified: '2026-12-23'
name: Ruvo
nav: Providers
network: true
overview: 'Ruvo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Payments, Cross-Border Payments, and Stablecoins.


  Ruvo''s developer surface includes pricing, support, engineering blog, and 17 more developer resources.'
plans:
- name: Ruvo Plans Pricing
  plan_count: 2
  slug: ruvo-plans-pricing
random_paper: 20
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 20.4
      score: 13.8
      weight: 0.15
    base: 17.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.76
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 13.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ruvo Domain Security
  slug: ruvo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ruvo
tags:
- Company
- Fintech
- Payments
- Cross-Border Payments
- Stablecoins
- Brazil
- Digital Wallet
- Consumer Banking
website: https://ruvo.com/
---
