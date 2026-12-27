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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
  score: 8.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for a0.dev mobile app builder platform, documented at the Mintlify docs site.
  name: a0.dev API
  slug: a0dev-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/a0dev/llms/a0dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/a0dev-llms.txt
- group: other
  href: https://artifacts.apis.io/a0dev/a2a/a0dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/a0dev-a2a.yml
- group: agent
  href: https://artifacts.apis.io/a0dev/well-known/a0dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/a0dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/a0dev/hosts/a0dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/a0dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/a0dev/vendors/a0dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/a0dev-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://a0.dev/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.a0.dev/development/android-fcm-setup
- group: auth
  href: https://artifacts.apis.io/a0dev/security/a0dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/a0dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://a0.dev
- group: commercial
  title: ''
  type: Pricing
  url: https://a0.dev/pricing
- group: company
  title: ''
  type: Blog
  url: https://a0.dev/blog
- group: docs
  title: ''
  type: Documentation
  url: https://a0.dev/showcase
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.a0.dev/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.a0.dev/.well-known/skills/index.json
coverage:
  checked: '2026-12-06'
  detail: Documentation is hosted on Mintlify and provides no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://docs.a0.dev
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-06'
description: a0.dev provides the world's fastest AI‑powered mobile app builder, enabling developers to create production‑ready iOS and Android applications that can be deployed to the App Store and Google Play in minutes. The platform automates UI design, code generation, testing, and publishing, leveraging artificial intelligence to accelerate development cycles and reduce time‑to‑market for mobile products.
image: https://a0.dev/og-image.png
layout: provider
modified: '2026-12-06'
name: a0.dev
nav: Providers
network: true
overview: 'a0.dev is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mobile, Artificial Intelligence, App Builder, and Software-as-a-Service.


  a0.dev''s developer surface includes getting-started guide, pricing, engineering blog, documentation, and 10 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.07
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 29.5
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 15.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/a0dev/a0dev-2026-12-08T090739.png
security:
- kind: domain-security
  name: a0.dev Domain Security
  slug: a0dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: a0dev
tags:
- Company
- Mobile
- Artificial Intelligence
- App Builder
- Software-as-a-Service
website: https://a0.dev
---
