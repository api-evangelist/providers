---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.mapmap.ai
  baseurl_source: declared
  description: 'MapMap AI API as documented publicly: 95 operations. Contract generated from the documentation by API Evangelist (2026-11-17); not the provider''s own document.'
  name: MapMap AI API
  slug: mapmap-ai-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/mapmap-ai/capabilities/mapmap-ai-capability-edges.yml
  title: MapMap AI Business Capability Map
  type: CapabilityMap
  url: capabilities/mapmap-ai-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/mapmap-ai/plans/mapmap-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mapmap-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mapmap-ai/rules/mapmap-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/mapmap-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/mapmap-ai/vocabulary/mapmap-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mapmap-ai-vocabulary.yml
- group: auth
  title: ''
  type: Security
  url: https://mapmap.ai/terms
- group: auth
  href: https://artifacts.apis.io/mapmap-ai/authentication/mapmap-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mapmap-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/mapmap-ai/conformance/mapmap-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mapmap-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mapmap-ai/llms/mapmap-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mapmap-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/mapmap-ai/well-known/mapmap-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mapmap-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/mapmap-ai/well-known/mapmap-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mapmap-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/mapmap-ai/hosts/mapmap-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mapmap-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/mapmap-ai/vendors/mapmap-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mapmap-ai-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://mapmap.ai/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mapmap.ai/terms
- group: start
  title: ''
  type: SignUp
  url: https://mapmap.ai/signup
- group: start
  title: ''
  type: Sandbox
  url: https://mapmap.ai/playground
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mapmap.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://mapmap.ai/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://mapmap.ai/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Mapmapai
- group: docs
  title: ''
  type: Documentation
  url: https://mapmap.ai/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://mapmap.ai/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://mapmap.ai/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://mapmap.ai/docs/api-reference
- group: auth
  href: https://artifacts.apis.io/mapmap-ai/security/mapmap-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mapmap-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mapmap-ai/security/mapmap-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mapmap-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mapmap.ai/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mapmapai/mapmap-agent-skills
coverage:
  checked: '2026-11-17'
  detail: Documentation page is a JavaScript‑rendered single‑page app with no machine‑readable OpenAPI spec discovered.
  evidence:
  - status: 200
    url: https://mapmap.ai/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-17'
description: MapMap AI Ltd provides a self‑hostable navigation platform for AI agents and vehicle fleets. It offers routing for cars, vans, buses, two‑wheelers and pedestrians, with specialised truck routing and ADR dangerous‑goods compliance. The platform includes hosted APIs, an offline SDK, an MCP server, signed territory packages and a software bill of materials. Users can obtain a free tier of 50,000 calls per month and sign up for API keys directly from the website.
image: https://mapmap.ai/og/mapmap-og-2.jpg
layout: provider
modified: '2026-11-17'
name: MapMap AI
nav: Providers
network: true
overview: 'MapMap AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Navigation, Artificial Intelligence, Mapping, and Fleet Management.


  The MapMap AI catalog on APIs.io includes 1 Spectral governance ruleset.


  MapMap AI''s developer surface includes authentication, signup flow, sandbox, pricing, documentation, changelog, getting-started guide, and 21 more developer resources.'
plans:
- name: MapMap AI Plans Pricing
  plan_count: 4
  slug: mapmap-ai-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: MapMap AI API Rules
  rule_count: 37
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 2
  slug: mapmap-ai-rules
score:
  band: developing
  composite: 44.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    base: 41.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.63
  coverage:
    artifact_dirs: 18
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 52.8
    discoverability: 85.7
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mapmap-ai/mapmap-ai-2026-12-08T230038.png
security:
- kind: authentication
  name: MapMap AI Authentication
  slug: mapmap-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: MapMap AI Domain Security
  slug: mapmap-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: MapMap AI Vulnerability Disclosure
  slug: mapmap-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: mapmap-ai
tags:
- Company
- Navigation
- Artificial Intelligence
- Mapping
- Fleet Management
website: https://mapmap.ai/
---
