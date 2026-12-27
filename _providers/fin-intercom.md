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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: documented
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
  score: 4.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/fin-intercom/plans/fin-intercom-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fin-intercom-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/fin-intercom/llms/fin-intercom-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fin-intercom-llms.txt
- group: auth
  href: https://artifacts.apis.io/fin-intercom/well-known/fin-intercom-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fin-intercom-app-security.txt
- group: auth
  href: https://artifacts.apis.io/fin-intercom/well-known/fin-intercom-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fin-intercom-api-security.txt
- group: agent
  href: https://artifacts.apis.io/fin-intercom/well-known/fin-intercom-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fin-intercom-well-known.yml
- group: other
  href: https://artifacts.apis.io/fin-intercom/hosts/fin-intercom-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fin-intercom-hosts.yml
- group: other
  href: https://artifacts.apis.io/fin-intercom/vendors/fin-intercom-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fin-intercom-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://fin.ai/integrations/connectors/webhooks
- group: operate
  title: ''
  type: Support
  url: https://fin.ai/help/en
- group: start
  title: ''
  type: SignUp
  url: https://fin.ai/signup
- group: auth
  title: ''
  type: Security
  url: https://fin.ai/learn/category/security
- group: commercial
  title: ''
  type: Pricing
  url: https://fin.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://fin.ai/blog
- group: auth
  href: https://artifacts.apis.io/fin-intercom/security/fin-intercom-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fin-intercom-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fin-intercom/security/fin-intercom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fin-intercom-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fin.ai
coverage:
  checked: '2026-12-01'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found at known API hosts.
  evidence:
  - status: 406
    url: https://api.fin.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Fin provides AI-powered customer agent solutions, enabling businesses to automate support across voice, chat, email, and social channels. The platform offers specialized roles for service, ecommerce, and success, with features like AI engine, model training, and real-time integrations. Fin aims to improve customer onboarding, retention, and satisfaction through a unified AI-driven experience.
image: https://cdn.sanity.io/images/4bgok82s/monorepo-static-assets/c939b135727a4d1d83deb70504f834036388c896-2400x1260.jpg
layout: provider
modified: '2026-12-01'
name: Fin
nav: Providers
network: true
overview: 'Fin is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Customer Service, Automation, and Software-as-a-Service.


  Fin''s developer surface includes support, signup flow, pricing, engineering blog, and 12 more developer resources.'
plans:
- name: Fin Plans Pricing
  plan_count: 4
  slug: fin-intercom-plans-pricing
random_paper: 27
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 15.1
      score: 14.5
      weight: 0.15
    base: 19.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.03
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 66.1
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Fin Domain Security
  slug: fin-intercom-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Fin Vulnerability Disclosure
  slug: fin-intercom-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: fin-intercom
tags:
- Company
- Artificial Intelligence
- Customer Service
- Automation
- Software-as-a-Service
website: https://fin.ai
---
