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
api_count: 0
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.tenderd.com/
- group: agent
  href: https://artifacts.apis.io/tenderd/llms/tenderd-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tenderd-llms.txt
- group: other
  href: https://artifacts.apis.io/tenderd/hosts/tenderd-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tenderd-hosts.yml
- group: other
  href: https://artifacts.apis.io/tenderd/vendors/tenderd-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tenderd-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tenderd/security/tenderd-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tenderd-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tenderd/security/tenderd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tenderd-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tenderd.com/
- group: company
  title: ''
  type: Blog
  url: https://tenderd.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://tenderd.com/news
- group: operate
  title: ''
  type: FAQ
  url: https://tenderd.com/faq
- group: operate
  title: ''
  type: Support
  url: https://tenderd.com/contact-us
- group: start
  title: ''
  type: Login
  url: https://track.tenderd.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tenderd.com/product-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tenderd.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tenderd
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/tenderdtrack
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://tenderd.com/privacy-policy/
- group: other
  title: ''
  type: Subprocessors
  url: https://trust.tenderd.com/
- group: other
  title: ''
  type: ExitAssistance
  url: https://tenderd.com/product-terms/
coverage:
  checked: '2026-12-24'
  detail: TENDERD's product terms describe a customer TENDERD API with account API tokens for data export, but tenderd.com publishes no API documentation, its Integrations page reads 'Coming Soon....', and the only API-adjacent surface is the customer login portal at track.tenderd.com.
  evidence:
  - status: 200
    url: https://tenderd.com/product-terms/
  - status: 200
    url: https://tenderd.com/integration/
  - status: 200
    url: https://track.tenderd.com/
  - status: 200
    url: https://tenderd.com/faq/
  reason: customer-only-docs
  state: gated
created: '2026-12-24'
description: TENDERD (Tenderd Limited, founded 2018, Y Combinator-backed) builds an AI-powered fleet and equipment management platform for heavy industry - construction, logistics, mining, oil and gas, ports and marine. The platform provides real-time GPS tracking and geofencing, AI safety monitoring, predictive maintenance, fuel and energy management, emissions reporting, equipment allocation, logistics, financials and BI reporting, working with existing telematics devices and IoT sensors. Its product terms reference a customer-facing TENDERD API with API tokens for data export, but no public API documentation is published.
image: https://tenderd.com/wp-content/uploads/2026/01/Tenderd-Logo.png
layout: provider
modified: '2026-12-24'
name: TENDERD
nav: Providers
network: true
overview: 'TENDERD is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fleet Management, Equipment Management, Telematics, and Heavy Industry.


  TENDERD''s developer surface includes engineering blog, FAQ, support, and 16 more developer resources.'
plans:
- name: TENDERD Plans Pricing
  plan_count: 0
  slug: tenderd-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: TENDERD Rate Limits
  slug: tenderd-rate-limits
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    base: 15.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.47
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TENDERD Domain Security
  slug: tenderd-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: TENDERD Trust Center
  slug: tenderd-trust-center
  summary_line: SOC 2, ISO 27001, ISO 9001:2015, ISO 14001, ISO 45001:2018
slug: tenderd
tags:
- Company
- Fleet Management
- Equipment Management
- Telematics
- Heavy Industry
- Construction
- Artificial Intelligence
- IoT
website: https://www.tenderd.com/
---
