---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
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
  score: 33.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Raq API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-22); not the provider''s own document.'
  name: Raq API
  slug: raq-com-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/raq-com/rules/raq-com-rules.yml
  title: ''
  type: Spectral
  url: rules/raq-com-rules.yml
- group: design
  href: https://artifacts.apis.io/raq-com/json-ld/raq-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/raq-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/raq-com/vocabulary/raq-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/raq-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/raq-com/data-model/raq-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/raq-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/raq-com/cli/raq-com-cli.yml
  title: ''
  type: CLI
  url: cli/raq-com-cli.yml
- group: auth
  href: https://artifacts.apis.io/raq-com/authentication/raq-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/raq-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/raq-com/conformance/raq-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/raq-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/raq-com/llms/raq-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/raq-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/raq-com/well-known/raq-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/raq-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/raq-com/hosts/raq-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/raq-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/raq-com/vendors/raq-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/raq-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://raq.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://raq.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://raq.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://raq.com/blog
- group: start
  title: ''
  type: Login
  url: https://raq.com/login
- group: start
  title: ''
  type: SignUp
  url: https://raq.com/register
- group: start
  title: ''
  type: GettingStarted
  url: https://raq.com/agent-start.txt
- group: auth
  href: https://artifacts.apis.io/raq-com/security/raq-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/raq-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://raq.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://raq.com/mcp/v1
  - status: 200
    url: https://raq.com/
  reason: partner-login
  state: gated
created: '2026-11-22'
description: Raq provides a workspace that connects AI agents to business tools, enabling automation of tasks such as quoting, e‑signing, CRM updates, and workflow orchestration. The platform offers over 75 integrated tools, customizable modules, and features like automations, decision support, and a skill library. Users can sign in with email to access connectors for popular agents like Claude, ChatGPT, and Grok, and leverage Raq’s custom tooling for industries ranging from manufacturing to sales.
image: https://raq.com/share-cards/page/home/fb8e62b946acea2d6d362896f9b682e6.jpg
json_schemas:
- name: PostApiV1RightsCheckPacksPackIdChecksRequest
  property_count: 16
  slug: raq-com-post-api-v1-rights-check-packs-pack-id-checks-request
- name: PostApiV1RightsCheckPacksPackIdChecksResponse
  property_count: 1
  slug: raq-com-post-api-v1-rights-check-packs-pack-id-checks-response
jsonld:
- class_count: 2
  name: Raq Com Context
  property_count: 17
  slug: raq-com-context
layout: provider
modified: '2026-11-22'
name: Raq
nav: Providers
network: true
overview: 'Raq is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Automation, Workspace, Tools, and Integration.


  The Raq catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Raq''s developer surface includes CLI, authentication, pricing, engineering blog, signup flow, getting-started guide, and 14 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Raq API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: raq-com-rules
score:
  band: thin
  composite: 30.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 15.1
      score: 20.5
      weight: 0.15
    base: 29.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.53
  coverage:
    artifact_dirs: 20
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 25.7
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.5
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
    score: 20.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Raq Authentication
  slug: raq-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Raq Domain Security
  slug: raq-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: raq-com
tags:
- Artificial Intelligence
- Automation
- Workspace
- Tools
- Integration
website: https://raq.com/
---
