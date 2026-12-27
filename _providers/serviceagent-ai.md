---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API reference for ServiceAgent platform
  name: ServiceAgent API
  slug: serviceagent-api
- baseURL: https://process.serviceagent.ai
  baseurl_source: declared
  description: 'ServiceAgent API as documented publicly: 91 operations. Contract generated from the documentation by API Evangelist (2026-11-24); not the provider''s own document.'
  name: ServiceAgent API
  slug: serviceagent-ai-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/serviceagent-ai/plans/serviceagent-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/serviceagent-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/serviceagent-ai/rules/serviceagent-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/serviceagent-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/serviceagent-ai/vocabulary/serviceagent-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/serviceagent-ai-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/serviceagent-ai/cli/serviceagent-ai-cli.yml
  title: ''
  type: CLI
  url: cli/serviceagent-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/serviceagent-ai/changelog/serviceagent-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/serviceagent-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/serviceagent-ai/conformance/serviceagent-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/serviceagent-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/serviceagent-ai/llms/serviceagent-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/serviceagent-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/serviceagent-ai/a2a/serviceagent-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/serviceagent-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/serviceagent-ai/well-known/serviceagent-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/serviceagent-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/serviceagent-ai/hosts/serviceagent-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/serviceagent-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/serviceagent-ai/vendors/serviceagent-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/serviceagent-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/serviceagent-ai/packages/serviceagent-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/serviceagent-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/serviceagent-ai/packages/serviceagent-ai-packages.yml
  title: ''
  type: Packages
  url: packages/serviceagent-ai-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://serviceagent.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://help.serviceagent.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://serviceagent.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://serviceagent.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://serviceagent.ai/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mintlify
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.serviceagent.ai/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://developer.serviceagent.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.serviceagent.ai/changelog
- group: auth
  href: https://artifacts.apis.io/serviceagent-ai/security/serviceagent-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/serviceagent-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://serviceagent.ai/
coverage:
  checked: '2026-11-24'
  detail: API reference page is a JavaScript‑rendered SPA with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://docs.serviceagent.ai/api-reference
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-24'
description: ServiceAgent provides an AI-powered back‑office platform for home service businesses such as HVAC, plumbing, electrical, roofing and landscaping. Its suite of AI agents handles call answering, scheduling, CRM, billing, payments, reviews and marketing, automating the entire workflow from lead capture to invoicing, helping businesses increase efficiency and revenue.
image: https://serviceagent.ai/og/site-v2-home.png
layout: provider
modified: '2026-11-24'
name: ServiceAgent
nav: Providers
network: true
overview: 'ServiceAgent is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Home Services, Automation, Software-as-a-Service, and Service Management.


  The ServiceAgent catalog on APIs.io includes 1 Spectral governance ruleset.


  ServiceAgent''s developer surface includes CLI, changelog, support, pricing, getting-started guide, documentation, API reference, and 17 more developer resources.'
plans:
- name: ServiceAgent Plans Pricing
  plan_count: 7
  slug: serviceagent-ai-plans-pricing
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: ServiceAgent API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: serviceagent-ai-rules
score:
  band: thin
  composite: 36.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 36.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.81
  coverage:
    artifact_dirs: 18
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 48.8
    discoverability: 64.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ServiceAgent Domain Security
  slug: serviceagent-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: serviceagent-ai
tags:
- Artificial Intelligence
- Home Services
- Automation
- Software-as-a-Service
- Service Management
website: https://serviceagent.ai/
---
