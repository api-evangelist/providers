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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/floatbot/plans/floatbot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/floatbot-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/floatbot/conformance/floatbot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/floatbot-conformance.yml
- group: agent
  href: https://artifacts.apis.io/floatbot/llms/floatbot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/floatbot-llms.txt
- group: agent
  href: https://artifacts.apis.io/floatbot/well-known/floatbot-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/floatbot-well-known.yml
- group: other
  href: https://artifacts.apis.io/floatbot/hosts/floatbot-hosts.yml
  title: ''
  type: Hosts
  url: hosts/floatbot-hosts.yml
- group: other
  href: https://artifacts.apis.io/floatbot/vendors/floatbot-vendors.yml
  title: ''
  type: Vendors
  url: vendors/floatbot-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://floatbot.ai/terms-and-condition
- group: operate
  title: ''
  type: Support
  url: https://floatbot.ai/support
- group: start
  title: ''
  type: Sandbox
  url: https://floatbot.ai/console/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://floatbot.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://floatbot.ai/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://floatbot.ai/news
- group: start
  title: ''
  type: Login
  url: https://floatbot.ai/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://floatbot.ai/developers/
- group: company
  title: ''
  type: Blog
  url: https://floatbot.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://floatbot.ai/developers/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://dev.floatbot.ai/
- group: auth
  href: https://artifacts.apis.io/floatbot/security/floatbot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/floatbot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://floatbot.ai/
coverage:
  checked: '2026-11-15'
  detail: Developer documentation at https://floatbot.ai/developers/ provides HTML pages but no machine‑readable OpenAPI/GraphQL/AsyncAPI spec.
  evidence:
  - status: 200
    url: https://floatbot.ai/developers/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: Floatbot AI Platform provides voice, chat, email, and text automation for regulated industries such as insurance, banking, healthcare, and BPO. It offers AI agents that handle inbound/outbound calls, claim processing, debt collection, and customer support with compliance, accuracy, and real‑time guidance. The platform includes a suite of services like FloatGPT, RAG cognitive search, Speech‑to‑Text API, and integration hubs for major contact‑center solutions.
image: https://floatbot.ai/images/opengraph_image.png?v=4
layout: provider
modified: '2026-11-15'
name: Floatbot
nav: Providers
network: true
overview: 'Floatbot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI Platform, Conversational AI, Voice AI, Insurance, and Collection.


  Floatbot''s developer surface includes support, sandbox, pricing, engineering blog, getting-started guide, documentation, and 13 more developer resources.'
plans:
- name: Floatbot Plans Pricing
  plan_count: 4
  slug: floatbot-plans-pricing
random_paper: 19
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.33
      facet: regulatory
      mean: 16.6
      score: 18.8
      weight: 0.15
    base: 29.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.4
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 44.2
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 29.4
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 18.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/floatbot/floatbot-2026-12-08T205949.png
security:
- kind: domain-security
  name: Floatbot Domain Security
  slug: floatbot-domain-security
  summary_line: TLSv1.3 · DMARC
slug: floatbot
tags:
- AI Platform
- Conversational AI
- Voice AI
- Insurance
- Collection
- Healthcare
- Banking
- Lending
website: https://floatbot.ai/
---
