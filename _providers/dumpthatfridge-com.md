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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Baby is the Increatus A2A agent. Text in, text out over the A2A 1.0 JSON-RPC and HTTP+JSON bindings at /a2a. Skills: products (search the UK shop for in-stock items and return a buy link), property (r'
  name: Baby (Jingin) A2A Agent
  slug: baby-a2a-agent
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/dumpthatfridge-com/plans/dumpthatfridge-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dumpthatfridge-com-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/dumpthatfridge-com/a2a/dumpthatfridge-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/dumpthatfridge-com-a2a.yml
- group: other
  href: https://artifacts.apis.io/dumpthatfridge-com/hosts/dumpthatfridge-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/dumpthatfridge-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/dumpthatfridge-com/integrations/dumpthatfridge-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/dumpthatfridge-com-integration-edges.yml
- group: company
  title: ''
  type: Website
  url: https://dumpthatfridge.com/
- group: docs
  title: ''
  type: Documentation
  url: https://dumpthatfridge.com/baby
- group: operate
  title: ''
  type: Support
  url: https://dumpthatfridge.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dumpthatfridge.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dumpthatfridge.com/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://dumpthatfridge.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://dumpthatfridge.com/baby/pop-ups
- group: auth
  href: https://artifacts.apis.io/dumpthatfridge-com/security/dumpthatfridge-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dumpthatfridge-com-domain-security.yml
created: '2026-12-23'
description: 'Increatus is a Peckham, London business (Unit 44, 48 Rye Lane) that runs a WhatsApp and Telegram shop for crystals, gifts, pet products and wall art, the Dump That Fridge world food library and cooking show, and Baby (Jingin), a working A2A agent. Baby publishes an A2A Agent Card at dumpthatfridge.com (and increatus.com) and answers text requests over JSON-RPC and HTTP+JSON: finding in-stock products with a link to buy, sourcing UK property against a requirement with Property in 28 Days, listing and opening Pop Up seller storefronts, naming other A2A agents that can do a job, and running the game 72: The Celestial Conflict.'
image: https://dumpthatfridge.com/public/show/media/img/cheers.jpg
layout: provider
modified: '2026-12-23'
name: Increatus
nav: Providers
network: true
overview: 'Increatus is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, A2A, AI Agents, E-Commerce, and Marketplace.


  Increatus'' developer surface includes documentation, support, pricing, and 9 more developer resources.'
plans:
- name: Increatus Plans Pricing
  plan_count: 1
  slug: dumpthatfridge-com-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Increatus Rate Limits
  slug: dumpthatfridge-com-rate-limits
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 17.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.5
  coverage:
    artifact_dirs: 10
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 66.1
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Increatus Domain Security
  slug: dumpthatfridge-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: dumpthatfridge-com
tags:
- Company
- A2A
- AI Agents
- E-Commerce
- Marketplace
- Property
- United Kingdom
- WhatsApp
website: https://dumpthatfridge.com/
---
