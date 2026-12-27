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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Referna provides referral circles for independent experts. The API reference is not publicly available as a machine‑readable contract.
  name: Referna API
  slug: referna-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/referna-com/plans/referna-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/referna-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/referna-com/llms/referna-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/referna-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/referna-com/well-known/referna-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/referna-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/referna-com/hosts/referna-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/referna-com-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://referna.com/newsroom/
- group: start
  title: ''
  type: Login
  url: https://referna.com/signin/?return_to=%2Fonboarding%2F
- group: auth
  href: https://artifacts.apis.io/referna-com/security/referna-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/referna-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://referna.com/
- group: company
  title: ''
  type: About
  url: https://referna.com/about/
- group: commercial
  title: ''
  type: Pricing
  url: https://referna.com/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://referna.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://referna.com/terms/
coverage:
  checked: '2026-11-23'
  detail: The provider's website offers human‑readable pricing and terms pages but does not publish any OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL contract.
  evidence:
  - status: 200
    url: https://referna.com/pricing/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: Referna provides referral circles for independent experts serving tech companies, enabling trusted peer-to-peer client introductions. Founded by seasoned entrepreneurs Yaniv Nizan and Matan Protter, the platform leverages years of experience building networks and products. It offers a streamlined application process, a $20 store credit, and tools like meeting tokens and badges to facilitate collaborations. Referna aims to make business development predictable by matching professionals into small circles that refer clients to each other, fostering reliable growth opportunities.
image: https://referna.com/images/og-share-1200x630.png
layout: provider
modified: '2026-11-22'
name: Referna
nav: Providers
network: true
overview: 'Referna is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Referrals, Tech, Independent Experts, and Networking.


  Referna''s developer surface includes pricing and 11 more developer resources.'
plans:
- name: Referna Plans Pricing
  plan_count: 4
  slug: referna-com-plans-pricing
random_paper: 23
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 18.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.8
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 18.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Referna Domain Security
  slug: referna-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: referna-com
tags:
- Company
- Referrals
- Tech
- Independent Experts
- Networking
website: https://referna.com/
---
