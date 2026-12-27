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
    agent_skills: verified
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
  score: 4.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://apphive.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.apphive.io/en/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.apphive.io/en/
- group: commercial
  title: ''
  type: Pricing
  url: https://apphive.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://apphive.dev
- group: commercial
  title: ''
  type: TermsOfService
  url: https://apphive.dev/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://apphive.dev/privacy
- group: operate
  title: ''
  type: Support
  url: https://comunidad.apphive.io
- group: auth
  href: https://artifacts.apis.io/apphive/security/apphive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apphive-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/apphive/llms/apphive-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/apphive-llms.txt
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://apphive.io/.well-known/agent-skills/index.json
created: '2026-07-17'
description: Apphive is a no-code, AI-assisted platform for building native iOS and Android mobile applications without writing code. A visual drag-and-drop editor with live phone previews lets makers assemble screens and app logic, add native device capabilities (GPS and maps, push notifications, camera, authentication, databases, in-app purchases), connect third-party APIs and payment gateways such as Stripe and Openpay, and then compile and publish finished apps to the Apple App Store and Google Play. Vertical marketplace templates cover delivery, taxi, e-commerce, real estate, gym management, and more. Apphive is backed by 500 Global. This profile is maintained in the API Evangelist network.
image: https://apphive.io/brand/og.png
layout: provider
modified: '2026-07-17'
name: Apphive
nav: Providers
network: true
overview: 'Apphive is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, No-Code, Low-Code, App Builder, and Mobile.


  Apphive''s developer surface includes documentation, pricing, signup flow, support, and 7 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 12.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.29
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 24.9
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 10.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apphive/apphive-2026-07-25T200733.png
security:
- kind: domain-security
  name: Apphive Domain Security
  slug: apphive-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: apphive
tags:
- Company
- No-Code
- Low-Code
- App Builder
- Mobile
- iOS
- Android
- App Development
website: https://apphive.io
---
