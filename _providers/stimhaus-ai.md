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
  band: agent-aware
  dimensions:
    agent_card: conformant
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
  score: 5.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/stimhaus-ai/llms/stimhaus-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stimhaus-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/stimhaus-ai/a2a/stimhaus-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/stimhaus-ai-a2a.yml
- group: other
  href: https://artifacts.apis.io/stimhaus-ai/hosts/stimhaus-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stimhaus-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/stimhaus-ai/vendors/stimhaus-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stimhaus-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stimhaus.ai/mentions-legales
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stimhaus.ai/confidentialite
- group: start
  title: ''
  type: Login
  url: https://stimhaus.ai/dashboard/login
- group: auth
  href: https://artifacts.apis.io/stimhaus-ai/security/stimhaus-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stimhaus-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stimhaus.ai/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://stimhaus.ai/mcp
  - status: 200
    url: https://stimhaus.ai/
  reason: no-developer-program
  state: none
created: '2026-11-26'
description: Stimhaus provides the Emma bubble, an AI‑powered conversational assistant that integrates with websites and WhatsApp to answer customer queries, handle bookings, and automate sales interactions in multiple languages. The service offers a free tier with up to 100 replies per month and paid plans for larger businesses, targeting retailers, restaurants, and service providers across Europe. It emphasizes privacy, no audio recordings, and seamless integration with platforms like Shopify, WordPress, and Wix.
image: https://stimhaus.ai/og/og-bulle-fr.jpg
layout: provider
modified: '2026-11-26'
name: Stimhaus
nav: Providers
network: true
overview: Stimhaus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Conversational Assistant, WhatsApp, E-Commerce, and Customer Service.
random_paper: 5
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 15.1
      score: 11.0
      weight: 0.15
    base: 11.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.47
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Stimhaus Domain Security
  slug: stimhaus-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: stimhaus-ai
tags:
- Artificial Intelligence
- Conversational Assistant
- WhatsApp
- E-Commerce
- Customer Service
- Company
website: https://stimhaus.ai/
---
