---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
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
  score: 4.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The ArchiLabs SDK embeds parametric design canvases, smart components, validation rules, events and export workflows into other applications through a React component (@archilabs/sdk, ArchiLabsCanvas)
  name: ArchiLabs SDK and Project API
  slug: archilabs-sdk
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/archilabs/plans/archilabs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/archilabs-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/archilabs/components/archilabs-components.yml
  title: ''
  type: Components
  url: components/archilabs-components.yml
- group: auth
  href: https://artifacts.apis.io/archilabs/authentication/archilabs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/archilabs-authentication.yml
- group: auth
  href: https://artifacts.apis.io/archilabs/well-known/archilabs-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/archilabs-app-security.txt
- group: agent
  href: https://artifacts.apis.io/archilabs/well-known/archilabs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/archilabs-well-known.yml
- group: other
  href: https://artifacts.apis.io/archilabs/hosts/archilabs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/archilabs-hosts.yml
- group: build
  href: https://artifacts.apis.io/archilabs/integrations/archilabs-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/archilabs-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/archilabs/vendors/archilabs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/archilabs-vendors.yml
- group: auth
  href: https://artifacts.apis.io/archilabs/security/archilabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/archilabs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://archilabs.ai
- group: docs
  title: ''
  type: Documentation
  url: https://archilabs.ai/guides
- group: build
  title: ''
  type: SDKs
  url: https://archilabs.ai/sdk
- group: company
  title: ''
  type: Blog
  url: https://archilabs.ai/posts
- group: commercial
  title: ''
  type: Pricing
  url: https://archilabs.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://app.archilabs.ai
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.archilabs.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.archilabs.ai/tos.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.archilabs.ai/privacy.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/archilabs-ai/
created: '2026-12-09'
description: ArchiLabs builds AI design automation for architecture, engineering and construction. ArchiLabs Desktop is an AI teammate that creates and edits native models and drawings in Revit and AutoCAD from a task, a PDF or a screen recording, and ArchiLabs Studio covers workflows for data centers, MEP, fire protection, general contractors and modular housing. The ArchiLabs SDK embeds parametric design canvases, smart components, validation rules, events and export workflows into other applications through a React component or iframe, with REST project API access and WebSocket workflow events. The company was founded in 2024 in San Francisco and is backed by Y Combinator.
image: https://archilabs.ai/images/archilabs-family-social.png
layout: provider
modified: '2026-12-09'
name: ArchiLabs
nav: Providers
network: true
overview: 'ArchiLabs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Architecture, BIM, and CAD.


  ArchiLabs'' developer surface includes authentication, documentation, engineering blog, pricing, and 15 more developer resources.'
plans:
- name: ArchiLabs Plans Pricing
  plan_count: 2
  slug: archilabs-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: ArchiLabs Rate Limits
  slug: archilabs-rate-limits
score:
  band: thin
  composite: 26.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 24.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.45
  coverage:
    artifact_dirs: 12
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 59.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 57.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ArchiLabs Authentication
  slug: archilabs-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ArchiLabs Domain Security
  slug: archilabs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: archilabs
tags:
- Company
- Artificial Intelligence
- Architecture
- BIM
- CAD
- Design Automation
- Revit
- AutoCAD
- Data Center
- Construction
website: https://archilabs.ai
---
