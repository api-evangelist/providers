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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://mcp.planwright.tools
  baseurl_source: declared
  description: 'PlanWright API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-21); not the provider''s own document.'
  name: PlanWright API
  slug: planwright-tools-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/planwright-tools/capabilities/planwright-tools-capability-edges.yml
  title: PlanWright Business Capability Map
  type: CapabilityMap
  url: capabilities/planwright-tools-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/planwright-tools/plans/planwright-tools-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/planwright-tools-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/planwright-tools/rules/planwright-tools-rules.yml
  title: ''
  type: Spectral
  url: rules/planwright-tools-rules.yml
- group: design
  href: https://artifacts.apis.io/planwright-tools/vocabulary/planwright-tools-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/planwright-tools-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/planwright-tools/authentication/planwright-tools-authentication.yml
  title: ''
  type: Authentication
  url: authentication/planwright-tools-authentication.yml
- group: design
  href: https://artifacts.apis.io/planwright-tools/conformance/planwright-tools-conformance.yml
  title: ''
  type: Conformance
  url: conformance/planwright-tools-conformance.yml
- group: agent
  href: https://artifacts.apis.io/planwright-tools/llms/planwright-tools-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/planwright-tools-llms.txt
- group: agent
  href: https://artifacts.apis.io/planwright-tools/well-known/planwright-tools-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/planwright-tools-well-known.yml
- group: other
  href: https://artifacts.apis.io/planwright-tools/hosts/planwright-tools-hosts.yml
  title: ''
  type: Hosts
  url: hosts/planwright-tools-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://planwright.tools/trust/silverback-cto
- group: start
  title: ''
  type: Login
  url: https://planwright.tools/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/planwright
- group: operate
  title: ''
  type: ChangeLog
  url: https://planwright.tools/docs/release-notes
- group: docs
  title: ''
  type: APIReference
  url: https://planwright.tools/docs/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://planwright.tools/docs/mcp-setup
- group: auth
  href: https://artifacts.apis.io/planwright-tools/security/planwright-tools-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/planwright-tools-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://planwright.tools/
- group: docs
  title: ''
  type: Documentation
  url: https://planwright.tools/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://planwright.tools/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://planwright.tools/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://planwright.tools/terms
- group: operate
  title: ''
  type: Support
  url: https://planwright.tools/compliance
coverage:
  checked: '2026-11-21'
  detail: Documentation is provided as HTML pages without a published OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL contract.
  evidence:
  - status: 200
    url: https://planwright.tools/docs/reference
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: PlanWright provides a control plane for autonomous software agents, enabling teams to define objectives, have AI agents execute code, and enforce human‑approved acceptance gates. The platform automates planning, coding, testing, and audit‑ready signing of work, integrating with Claude and other LLMs. It offers free tier for single users, paid plans for teams and enterprises, and supports SOC 2‑ready audit trails. Documentation, pricing, and compliance details are publicly available.
image: https://planwright.tools/opengraph-image?939a84858204d0e8
layout: provider
modified: '2026-11-21'
name: PlanWright
nav: Providers
network: true
overview: 'PlanWright is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Automation, Agents, Software, and Platform.


  The PlanWright catalog on APIs.io includes 1 Spectral governance ruleset.


  PlanWright''s developer surface includes authentication, changelog, API reference, getting-started guide, documentation, pricing, support, and 15 more developer resources.'
plans:
- name: PlanWright Plans Pricing
  plan_count: 4
  slug: planwright-tools-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: PlanWright API Rules
  rule_count: 23
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 1
  slug: planwright-tools-rules
score:
  band: developing
  composite: 40.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 39.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.41
  coverage:
    artifact_dirs: 17
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 12.2
    developer_ergonomics: 44.2
    discoverability: 73.2
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.4
  provenance:
    conformance: first-party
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
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: PlanWright Authentication
  slug: planwright-tools-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: PlanWright Domain Security
  slug: planwright-tools-domain-security
  summary_line: TLSv1.2 · DMARC
slug: planwright-tools
tags:
- Artificial Intelligence
- Automation
- Agents
- Software
- Platform
website: https://planwright.tools/
---
