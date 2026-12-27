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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: HAVN provides a real‑estate open‑house management API documented at https://havnre.app/docs/.
  name: HAVN API
  slug: havn-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/havnre-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/havnre-app/llms/havnre-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/havnre-app-llms.txt
- group: other
  href: https://artifacts.apis.io/havnre-app/hosts/havnre-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/havnre-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/havnre-app/vendors/havnre-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/havnre-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://havnre.app/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://havnre.app/privacy/
- group: auth
  href: https://artifacts.apis.io/havnre-app/security/havnre-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/havnre-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://havnre.app/
- group: docs
  title: ''
  type: Documentation
  url: https://havnre.app/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://havnre.app/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://havnre.app/getting-started/
- group: commercial
  title: ''
  type: Pricing
  url: https://havnre.app/pricing/
coverage:
  checked: '2026-11-11'
  detail: Documentation is served as a JavaScript‑rendered site with no machine‑readable spec discovered.
  evidence:
  - status: 200
    url: https://havnre.app/docs/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-11'
description: HAVN is an open‑house and showing‑first real estate CRM for agents, teams, and agencies. It provides lead capture via iPad kiosk sign‑in, AI‑driven follow‑ups, detailed analytics, and seller reports. The platform streamlines open house management, integrates QR check‑in, and supports MCP‑enabled AI workflows for automated communications and data insights.
image: https://havnre.app/havn-ui-kit.png
layout: provider
modified: '2026-11-11'
name: HAVN
nav: Providers
network: true
overview: 'HAVN is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, CRM, Lead Management, OpenHouse, and Artificial Intelligence.


  HAVN''s developer surface includes documentation, API reference, getting-started guide, pricing, and 8 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 11.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.18
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 6.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.2
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/havnre-app/havnre-app-2026-12-08T214000.png
security:
- kind: domain-security
  name: HAVN Domain Security
  slug: havnre-app-domain-security
  summary_line: TLSv1.3 · DMARC
slug: havnre-app
tags:
- Real Estate
- CRM
- Lead Management
- OpenHouse
- Artificial Intelligence
website: https://havnre.app/
---
