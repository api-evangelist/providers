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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Frely API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-09); not the provider''s own document.'
  name: Frely API
  slug: frely-cloud-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/frely-cloud/plans/frely-cloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/frely-cloud-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/frely-cloud/rules/frely-cloud-rules.yml
  title: ''
  type: Spectral
  url: rules/frely-cloud-rules.yml
- group: design
  href: https://artifacts.apis.io/frely-cloud/vocabulary/frely-cloud-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/frely-cloud-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/frely-cloud/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/frely-cloud/cli/frely-cloud-cli.yml
  title: ''
  type: CLI
  url: cli/frely-cloud-cli.yml
- group: auth
  href: https://artifacts.apis.io/frely-cloud/authentication/frely-cloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/frely-cloud-authentication.yml
- group: design
  href: https://artifacts.apis.io/frely-cloud/conformance/frely-cloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/frely-cloud-conformance.yml
- group: agent
  href: https://artifacts.apis.io/frely-cloud/llms/frely-cloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/frely-cloud-llms.txt
- group: other
  href: https://artifacts.apis.io/frely-cloud/hosts/frely-cloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/frely-cloud-hosts.yml
- group: other
  href: https://artifacts.apis.io/frely-cloud/vendors/frely-cloud-vendors.yml
  title: ''
  type: Vendors
  url: vendors/frely-cloud-vendors.yml
- group: build
  href: https://artifacts.apis.io/frely-cloud/packages/frely-cloud-packages.yml
  title: ''
  type: SDKs
  url: packages/frely-cloud-packages.yml
- group: build
  href: https://artifacts.apis.io/frely-cloud/packages/frely-cloud-packages.yml
  title: ''
  type: Packages
  url: packages/frely-cloud-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://frely.cloud/terms/
- group: operate
  title: ''
  type: Support
  url: https://frely.cloud/support/
- group: auth
  title: ''
  type: Security
  url: https://frely.cloud/security/
- group: start
  title: ''
  type: Sandbox
  url: https://frely.cloud/connect/sandbox/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://frely.cloud/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://frely.cloud/pricing/
- group: company
  title: ''
  type: Blog
  url: https://frely.cloud/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://frely.cloud/docs/
- group: auth
  href: https://artifacts.apis.io/frely-cloud/security/frely-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/frely-cloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://frely.cloud/
coverage:
  checked: '2026-11-09'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://frely.cloud/docs/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: Frely is an AI‑enabled platform that lets ChatGPT, Claude and other large‑language‑model apps control your computers, browsers and custom agents. It offers a web portal, CLI and desktop app for creating, managing and running models, with invite‑only access and pricing plans for creators and teams.
image: https://frely.cloud/og-image.png
layout: provider
modified: '2026-11-08'
name: Frely
nav: Providers
network: true
overview: 'Frely is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Integration and Computer access.


  The Frely catalog on APIs.io includes 1 Spectral governance ruleset.


  Frely''s developer surface includes CLI, authentication, support, sandbox, pricing, engineering blog, getting-started guide, and 15 more developer resources.'
plans:
- name: Frely Plans Pricing
  plan_count: 3
  slug: frely-cloud-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: Frely API Rules
  rule_count: 27
  severity_counts:
    error: 25
    hint: 0
    info: 1
    warn: 1
  slug: frely-cloud-rules
score:
  band: thin
  composite: 36.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 34.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.42
  coverage:
    artifact_dirs: 20
    catalog_earned: 44.8
    catalog_earned_first_party: 12.0
    catalog_gap: 70.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 13.1
    developer_ergonomics: 59.8
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 36.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/frely-cloud/frely-cloud-2026-12-08T210822.png
security:
- kind: authentication
  name: Frely Authentication
  slug: frely-cloud-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Frely Domain Security
  slug: frely-cloud-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: frely-cloud
tags:
- AI Integration
- Computer access
website: https://frely.cloud/
---
