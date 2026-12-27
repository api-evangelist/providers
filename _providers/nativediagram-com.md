---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/nativediagram-com/plans/nativediagram-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nativediagram-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nativediagram-com/changelog/nativediagram-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nativediagram-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/nativediagram-com/authentication/nativediagram-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nativediagram-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/nativediagram-com/llms/nativediagram-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nativediagram-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/nativediagram-com/well-known/nativediagram-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nativediagram-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/nativediagram-com/hosts/nativediagram-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nativediagram-com-hosts.yml
- group: start
  title: ''
  type: Sandbox
  url: https://nativediagram.com/console/
- group: start
  title: ''
  type: Login
  url: https://nativediagram.com/accounts/login/?next=/
- group: operate
  title: ''
  type: ChangeLog
  url: https://nativediagram.com/release-notes/
- group: auth
  href: https://artifacts.apis.io/nativediagram-com/security/nativediagram-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nativediagram-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nativediagram.com/
- group: docs
  title: ''
  type: Documentation
  url: https://nativediagram.com/docs/start/
- group: docs
  title: ''
  type: APIReference
  url: https://nativediagram.com/docs/start/
- group: start
  title: ''
  type: GettingStarted
  url: https://nativediagram.com/docs/start/
- group: commercial
  title: ''
  type: Pricing
  url: https://nativediagram.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nativediagram.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nativediagram.com/privacy/
coverage:
  checked: '2026-11-19'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://nativediagram.com/docs/start/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-19'
description: NativeDiagram provides AI‑assisted editable SmartArt for Microsoft Office documents. Users can generate diagrams, process flows, and hierarchical charts via large language model assistants like Claude and ChatGPT, then edit them directly in Word or PowerPoint. The service offers templates, a skill for document creation, and a pricing model with a free tier. It aims to streamline report and presentation creation by keeping SmartArt fully editable after AI generation.
image: https://nativediagram.com/static/brand/og-image.png
layout: provider
modified: '2026-11-19'
name: NativeDiagram
nav: Providers
network: true
overview: 'NativeDiagram is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Smart Art, AI Assistant, and Microsoft Office.


  NativeDiagram''s developer surface includes changelog, authentication, sandbox, documentation, API reference, getting-started guide, pricing, and 10 more developer resources.'
plans:
- name: NativeDiagram Plans Pricing
  plan_count: 3
  slug: nativediagram-com-plans-pricing
random_paper: 16
score:
  band: thin
  composite: 27.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 17.9
      score: 15.2
      weight: 0.15
    base: 28.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.73
  coverage:
    artifact_dirs: 11
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 46.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: NativeDiagram Authentication
  slug: nativediagram-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: NativeDiagram Domain Security
  slug: nativediagram-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: nativediagram-com
tags:
- Smart Art
- AI Assistant
- Microsoft Office
website: https://nativediagram.com/
---
