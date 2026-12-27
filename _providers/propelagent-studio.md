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
- description: API for PropelAgent MCP as documented
  name: PropelAgent MCP API
  slug: propelagent-mcp-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/propelagent-studio/llms/propelagent-studio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/propelagent-studio-llms.txt
- group: agent
  href: https://artifacts.apis.io/propelagent-studio/well-known/propelagent-studio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/propelagent-studio-well-known.yml
- group: other
  href: https://artifacts.apis.io/propelagent-studio/hosts/propelagent-studio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/propelagent-studio-hosts.yml
- group: other
  href: https://artifacts.apis.io/propelagent-studio/vendors/propelagent-studio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/propelagent-studio-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://propelagent.studio/terms
- group: operate
  title: ''
  type: Support
  url: https://propelagent.studio/help/tiendanube
- group: start
  title: ''
  type: SignUp
  url: https://propelagent.studio/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://propelagent.studio/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://propelagent.studio/docs/mcp
- group: auth
  href: https://artifacts.apis.io/propelagent-studio/security/propelagent-studio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/propelagent-studio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://propelagent.studio/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://propelagent.studio/api/mcp
  - status: 200
    url: https://propelagent.studio/
  reason: partner-login
  state: gated
created: '2026-11-21'
description: PropelAgent is a SaaS platform that enables businesses to create AI-powered agents that integrate with real‑time data sources. These agents can communicate via WhatsApp, Instagram, Facebook Messenger, and web chat, handling inventory, pricing, scheduling, and lead capture automatically. The service offers tiered plans, including a free tier, and supports integrations with e‑commerce, CRM, and MLS systems, aiming to boost customer engagement and automate routine interactions.
image: https://propelagent.studio/og-image.png
layout: provider
modified: '2026-11-21'
name: PropelAgent
nav: Providers
network: true
overview: 'PropelAgent is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Software-as-a-Service, Chatbots, Automation, and Customer Engagement.


  PropelAgent''s developer surface includes support, signup flow, documentation, and 8 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 17.9
      score: 14.1
      weight: 0.15
    base: 14.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.2
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.2
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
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
  name: PropelAgent Domain Security
  slug: propelagent-studio-domain-security
  summary_line: TLSv1.3 · HSTS
slug: propelagent-studio
tags:
- Artificial Intelligence
- Software-as-a-Service
- Chatbots
- Automation
- Customer Engagement
website: https://propelagent.studio/
---
