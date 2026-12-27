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
- description: API for SumGeniusAI's ChatGenius platform offering social media and messaging automation.
  name: SumGeniusAI API
  slug: sumgeniusai-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/sumgenius-ai/plans/sumgenius-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sumgenius-ai-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/sumgenius-ai/security/sumgenius-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/sumgenius-ai-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/sumgenius-ai/llms/sumgenius-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sumgenius-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/sumgenius-ai/well-known/sumgenius-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sumgenius-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/sumgenius-ai/well-known/sumgenius-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sumgenius-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/sumgenius-ai/hosts/sumgenius-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sumgenius-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/sumgenius-ai/vendors/sumgenius-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sumgenius-ai-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://sumgenius.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://sumgenius.ai/blog/
- group: auth
  href: https://artifacts.apis.io/sumgenius-ai/security/sumgenius-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sumgenius-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sumgenius-ai/security/sumgenius-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sumgenius-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sumgenius.ai/
coverage:
  checked: '2026-11-25'
  detail: The provider's website offers API documentation but no machine‑readable OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL specifications were found.
  evidence:
  - status: 404
    url: https://sumgenius.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: SumGeniusAI provides AI-powered automation for social media and messaging platforms, enabling small businesses to manage Instagram, Facebook, WhatsApp, Telegram, and SMS conversations. Founded in 2025 by two friends in Las Vegas, the company focuses on affordable, human‑centric tools that automate repetitive messaging while keeping real people available for support. Their ChatGenius product offers free forever plans and tiered paid options, handling up to thousands of monthly conversations with features like AI appointment booking, multilingual support, and integration with popular services. The team emphasizes transparency, honest marketing, and direct founder interaction.
image: https://sumgenius.ai/assets/images/ChatGenius_Landing.jpg
layout: provider
modified: '2026-11-25'
name: SumGeniusAI
nav: Providers
network: true
overview: 'SumGeniusAI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Chatbots, DM Automation, Appointment Booking, Lead Capture, and Content Scheduling.


  SumGeniusAI''s developer surface includes pricing, engineering blog, and 10 more developer resources.'
plans:
- name: SumGeniusAI Plans Pricing
  plan_count: 5
  slug: sumgenius-ai-plans-pricing
random_paper: 39
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.32
      facet: regulatory
      mean: 17.9
      score: 20.0
      weight: 0.15
    base: 16.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.31
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 16.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SumGeniusAI Domain Security
  slug: sumgenius-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SumGeniusAI Vulnerability Disclosure
  slug: sumgenius-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sumgenius-ai
tags:
- Chatbots
- DM Automation
- Appointment Booking
- Lead Capture
- Content Scheduling
website: https://sumgenius.ai/
---
