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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/nurix/security/nurix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nurix-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nurix.ai
- group: company
  title: ''
  type: Blog
  url: https://www.nurix.ai/resource/blogs
- group: operate
  title: ''
  type: Support
  url: https://www.nurix.ai/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nurix.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nurix.ai/terms-and-conditions
- group: build
  title: ''
  type: Integrations
  url: https://www.nurix.ai/integrations
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.nurix.ai/security-and-compliance
- group: auth
  title: ''
  type: Compliance
  url: https://www.nurix.ai/security-and-compliance
- group: agent
  href: https://artifacts.apis.io/nurix/llms/nurix-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nurix-llms.txt
created: '2026-07-17'
description: Nurix AI is an enterprise agentic AI platform for sales and customer support, delivering AI voice and chat agents that qualify leads, resolve support issues, and automate back-office operations across voice, chat, and messaging channels. Its products include NuPlay (customer-facing conversational AI agents) and NuStack (a workflow automation engine), backed by a library of 400+ pre-built integrations spanning CRM, contact-center (CCaaS), e-commerce/order-management, messaging, and scheduling systems. Nurix is backed by General Catalyst. As of this profile the company exposes no public developer API surface — engagement is via sales/demo and pre-built connectors rather than self-serve API keys or developer documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nurix.png
layout: provider
modified: '2026-08-08'
name: Nurix
nav: Providers
network: true
overview: 'Nurix is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Conversational AI, AI Agents, and Customer Service.


  Nurix''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.57
      facet: regulatory
      mean: 17.9
      score: 7.4
      weight: 0.15
    base: 9.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.93
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 7.9
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nurix/nurix-2026-08-07T185747.png
security:
- kind: domain-security
  name: Nurix Domain Security
  slug: nurix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Nurix Trust Center
  slug: nurix-trust-center
  summary_line: SOC 2, ISO 27001
slug: nurix
tags:
- Company
- Artificial Intelligence
- Conversational AI
- AI Agents
- Customer Service
- Sales
- Voice
- Automation
- Contact Center
website: https://www.nurix.ai
---
