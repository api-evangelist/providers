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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: NetFiscus provides financial management tools; API details are described on their website but no machine‑readable contract was found.
  name: NetFiscus API
  slug: netfiscus-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/netfiscus-com/plans/netfiscus-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/netfiscus-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/netfiscus-com/conformance/netfiscus-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/netfiscus-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/netfiscus-com/llms/netfiscus-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/netfiscus-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/netfiscus-com/well-known/netfiscus-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/netfiscus-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/netfiscus-com/hosts/netfiscus-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/netfiscus-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/netfiscus-com/vendors/netfiscus-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/netfiscus-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://netfiscus.com/security/
- group: start
  title: ''
  type: Login
  url: https://app.netfiscus.com/login
- group: company
  title: ''
  type: Blog
  url: https://netfiscus.com/blog/
- group: auth
  href: https://artifacts.apis.io/netfiscus-com/security/netfiscus-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/netfiscus-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/netfiscus-com/security/netfiscus-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/netfiscus-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://netfiscus.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://netfiscus.com/getting-started/
- group: commercial
  title: ''
  type: Pricing
  url: https://netfiscus.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://netfiscus.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://netfiscus.com/privacy/
coverage:
  checked: '2026-11-19'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite probing documented endpoints.
  evidence:
  - status: 0
    url: https://api.netfiscus.com/openapi.json
  - status: 404
    url: https://netfiscus.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: NetFiscus offers a personal finance tracking tool that lets users manually record and monitor their net worth across assets such as stocks, property, crypto, cash, and collectibles. The service provides analytics, money‑weighted returns, historical transaction records, and AI assistants like Claude and ChatGPT to answer portfolio questions. It operates without bank connections or subscriptions, emphasizing privacy and user‑controlled data.
image: https://netfiscus.com/images/app-mockups/hero-dark.png
layout: provider
modified: '2026-11-19'
name: NetFiscus
nav: Providers
network: true
overview: 'NetFiscus is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Personal Finance, Wealth Tracking, AI Assistant, and Multi-Currency.


  NetFiscus'' developer surface includes engineering blog, getting-started guide, pricing, and 13 more developer resources.'
plans:
- name: NetFiscus Plans Pricing
  plan_count: 5
  slug: netfiscus-com-plans-pricing
random_paper: 24
score:
  band: emerging
  composite: 25.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.79
      facet: regulatory
      mean: 17.9
      score: 29.8
      weight: 0.15
    base: 24.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.88
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 25.9
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NetFiscus Domain Security
  slug: netfiscus-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: NetFiscus Vulnerability Disclosure
  slug: netfiscus-com-vulnerability-disclosure
  summary_line: no policy recorded
slug: netfiscus-com
tags:
- Personal Finance
- Wealth Tracking
- AI Assistant
- Multi-Currency
website: https://netfiscus.com/
---
