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
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/flowstudio-app/vendors/flowstudio-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flowstudio-app-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/flowstudio-app/plans/flowstudio-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flowstudio-app-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/flowstudio-app/authentication/flowstudio-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flowstudio-app-authentication.yml
- group: agent
  href: https://artifacts.apis.io/flowstudio-app/llms/flowstudio-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flowstudio-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/flowstudio-app/well-known/flowstudio-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flowstudio-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/flowstudio-app/hosts/flowstudio-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flowstudio-app-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flowstudio.app/terms/
- group: auth
  title: ''
  type: Security
  url: https://flowstudio.app/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flowstudio.app/privacy/
- group: start
  title: ''
  type: Login
  url: https://prod.flowstudio.app/login
- group: company
  title: ''
  type: Blog
  url: https://learn.flowstudio.app/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.flowstudio.app/blog/create-user-onboarding-workflow-with-power-automate
- group: docs
  title: ''
  type: Documentation
  url: https://dev.flowstudio.app/
- group: auth
  href: https://artifacts.apis.io/flowstudio-app/security/flowstudio-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flowstudio-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flowstudio.app/
coverage:
  checked: '2026-11-08'
  detail: Documentation pages exist but no machine-readable API spec was found.
  evidence:
  - status: 404
    url: https://api.flowstudio.app/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: FlowStudio provides a Microsoft Power Automate monitoring platform with an MCP server and AI integration. It offers AI agents like ChatGPT, Claude, and Copilot to enhance workflow automation, along with consulting services for Power Platform and AI development. The site highlights monitoring, AI agent inclusion, and consulting for enterprises seeking to adopt AI-driven automation solutions.
image: https://flowstudio.app/og-image.png
layout: provider
modified: '2026-11-08'
name: FlowStudio
nav: Providers
network: true
overview: 'FlowStudio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Automation, Artificial Intelligence, Power Platform, Consulting, and Monitoring.


  FlowStudio''s developer surface includes authentication, engineering blog, getting-started guide, documentation, and 11 more developer resources.'
plans:
- name: FlowStudio Plans Pricing
  plan_count: 6
  slug: flowstudio-app-plans-pricing
random_paper: 30
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 13.2
      score: 17.4
      weight: 0.15
    base: 22.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.17
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flowstudio-app/flowstudio-app-2026-12-08T210104.png
security:
- kind: authentication
  name: FlowStudio Authentication
  slug: flowstudio-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: FlowStudio Domain Security
  slug: flowstudio-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: flowstudio-app
tags:
- Automation
- Artificial Intelligence
- Power Platform
- Consulting
- Monitoring
website: https://flowstudio.app/
---
