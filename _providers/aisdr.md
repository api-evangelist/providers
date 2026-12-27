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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: AI‑powered sales development platform API documented at the Guides section of the website.
  name: AiSDR API
  slug: aisdr-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/aisdr/plans/aisdr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aisdr-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/aisdr/llms/aisdr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aisdr-llms.txt
- group: agent
  href: https://artifacts.apis.io/aisdr/well-known/aisdr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aisdr-well-known.yml
- group: other
  href: https://artifacts.apis.io/aisdr/hosts/aisdr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aisdr-hosts.yml
- group: other
  href: https://artifacts.apis.io/aisdr/vendors/aisdr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aisdr-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.aisdr.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aisdr.com/terms/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.aisdr.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aisdr.com/privacy-statement/
- group: commercial
  title: ''
  type: Pricing
  url: https://aisdr.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://aisdr.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://aisdr.com/live-onboarding/
- group: docs
  title: ''
  type: Documentation
  url: https://help.aisdr.com/
- group: auth
  href: https://artifacts.apis.io/aisdr/security/aisdr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aisdr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aisdr.com/
coverage:
  checked: '2026-12-08'
  detail: Guides page renders a JavaScript shell that blocks extraction of a machine‑readable API spec.
  evidence:
  - status: 200
    url: https://aisdr.com/guides/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-07'
description: AiSDR provides an AI‑powered sales development platform that automates prospecting, outreach strategy, and multi‑channel engagement for B2B teams. The service integrates with HubSpot, Salesforce and Aircall, offering tools such as an AI GTM agent, AI sales assistant, and AI strategist to help generate leads, personalize messaging, and improve conversion rates. Founded in Y‑Combinator, AiSDR aims to replace manual SDR work with intelligent automation.
image: https://aisdr.com/wp-content/uploads/2025/10/Fb_li-Ads-18.png
layout: provider
modified: '2026-12-07'
name: AiSDR
nav: Providers
network: true
overview: 'AiSDR is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Sales, Automation, and B2B.


  AiSDR''s developer surface includes pricing, engineering blog, getting-started guide, documentation, and 11 more developer resources.'
plans:
- name: AiSDR Plans Pricing
  plan_count: 2
  slug: aisdr-plans-pricing
random_paper: 11
score:
  band: emerging
  composite: 23.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 15.1
      score: 20.5
      weight: 0.15
    base: 22.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.54
  coverage:
    artifact_dirs: 11
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 23.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: AiSDR Domain Security
  slug: aisdr-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: aisdr
tags:
- Company
- Artificial Intelligence
- Sales
- Automation
- B2B
- Software-as-a-Service
website: https://aisdr.com/
---
