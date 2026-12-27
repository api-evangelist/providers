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
    operation_distinctiveness: distinct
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
  score: 32.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Falcon Builder platform, providing endpoints for AI agent creation, workflow management, and integrations.
  name: Falcon Builder API
  slug: falcon-builder-api
- description: 'Falcon Builder API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-07); not the provider''s own document.'
  name: Falcon Builder API
  slug: falconbuilder-dev-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/falconbuilder-dev/plans/falconbuilder-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/falconbuilder-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/falconbuilder-dev/rules/falconbuilder-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/falconbuilder-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/falconbuilder-dev/vocabulary/falconbuilder-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/falconbuilder-dev-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/falconbuilder-dev/authentication/falconbuilder-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/falconbuilder-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/falconbuilder-dev/conformance/falconbuilder-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/falconbuilder-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/falconbuilder-dev/llms/falconbuilder-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/falconbuilder-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/falconbuilder-dev/well-known/falconbuilder-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/falconbuilder-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/falconbuilder-dev/hosts/falconbuilder-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/falconbuilder-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/falconbuilder-dev/vendors/falconbuilder-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/falconbuilder-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.falconbuilder.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.falconbuilder.dev/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.falconbuilder.dev/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://www.falconbuilder.dev/docs
- group: company
  title: ''
  type: Blog
  url: https://www.falconbuilder.dev/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.falconbuilder.dev/signup
- group: auth
  href: https://artifacts.apis.io/falconbuilder-dev/security/falconbuilder-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/falconbuilder-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://falconbuilder.dev/
coverage:
  checked: '2026-11-07'
  detail: Documentation is publicly available but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://www.falconbuilder.dev/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: Falcon Builder provides a no-code platform for building production AI agents. It enables users to create, customize, and deploy AI-driven chatbots, forms, and messaging interfaces across channels like WhatsApp and SMS. The platform offers workflow orchestration, human-in-the-loop, tool integration with major LLMs, and enterprise features such as SSO, encrypted credentials, and compliance controls.
image: https://www.falconbuilder.dev/falcon_builder_workflow_canvas.png
layout: provider
modified: '2026-11-07'
name: Falcon Builder
nav: Providers
network: true
overview: 'Falcon Builder is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, No-Code, Platform, Automation, and Workflows.


  The Falcon Builder catalog on APIs.io includes 1 Spectral governance ruleset.


  Falcon Builder''s developer surface includes authentication, pricing, documentation, engineering blog, signup flow, and 12 more developer resources.'
plans:
- name: Falcon Builder Plans Pricing
  plan_count: 4
  slug: falconbuilder-dev-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Falcon Builder API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: falconbuilder-dev-rules
score:
  band: thin
  composite: 27.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 26.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.3
  coverage:
    artifact_dirs: 17
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 12.0
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.3
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Falcon Builder Authentication
  slug: falconbuilder-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Falcon Builder Domain Security
  slug: falconbuilder-dev-domain-security
  summary_line: TLSv1.3 · DMARC
slug: falconbuilder-dev
tags:
- Artificial Intelligence
- No-Code
- Platform
- Automation
- Workflows
website: https://falconbuilder.dev/
---
