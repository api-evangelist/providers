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
  title: ''
  type: Compliance
  url: https://trust.tamlabs.ai/
- group: auth
  href: https://artifacts.apis.io/tamlabs/security/tamlabs-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tamlabs-trust-center.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tamlabs.ai/
- group: design
  href: https://artifacts.apis.io/tamlabs/lifecycle/tamlabs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tamlabs-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/tamlabs/hosts/tamlabs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tamlabs-hosts.yml
- group: build
  href: https://artifacts.apis.io/tamlabs/integrations/tamlabs-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tamlabs-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tamlabs/vendors/tamlabs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tamlabs-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tamlabs/security/tamlabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tamlabs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tamlabs.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tamlabs.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tamlabs.ai/terms
- group: other
  title: ''
  type: Subprocessors
  url: https://trust.tamlabs.ai/subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.tamlabs.ai/privacy
coverage:
  checked: '2026-12-24'
  detail: TamLabs sells its agent teams only through the hosted app at app.tamlabs.ai; www.tamlabs.ai links only privacy, terms and a Vanta trust center, there is no docs host, and the app bundle references no public API, while api.tamlabs.ai (observed, not documented) answers its root with a JSON 404.
  evidence:
  - status: 200
    url: https://www.tamlabs.ai/
  - status: 0
    url: https://docs.tamlabs.ai/
  - status: 404
    url: https://api.tamlabs.ai/
  - status: 404
    url: https://www.tamlabs.ai/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'TamLabs (Tamalpais Technologies Inc.) is a San Francisco company, backed by Y Combinator (Winter 2025), building agent teams for complex work: AI agent teams that deliver professional work products for finance, legal and enterprise workflows through its hosted web application. It publishes a Vanta trust center with SOC 2 Type 1 and Type 2 reports and a Better Stack status page, but no public developer API, documentation or SDKs.'
image: https://www.tamlabs.ai/og-image.png
layout: provider
modified: '2026-12-24'
name: TamLabs
nav: Providers
network: true
overview: TamLabs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Workflow Automation, and Enterprise AI.
random_paper: 20
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.91
      facet: regulatory
      mean: 15.1
      score: 21.2
      weight: 0.15
    base: 12.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.55
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TamLabs Domain Security
  slug: tamlabs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: TamLabs Trust Center
  slug: tamlabs-trust-center
  summary_line: SOC 2
slug: tamlabs
tags:
- Company
- Artificial Intelligence
- AI Agents
- Workflow Automation
- Enterprise AI
- Finance
- Legal
website: https://www.tamlabs.ai/
---
