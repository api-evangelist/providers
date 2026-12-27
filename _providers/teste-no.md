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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API tokens, CLI, and MCP tools for Teste.no.
  name: API & MCP
  slug: api-mcp
artifact_total: 9
asyncapis:
- description: ''
  name: Teste No Webhooks
  slug: teste-no-webhooks
common:
- group: other
  href: https://artifacts.apis.io/teste-no/capabilities/teste-no-capability-edges.yml
  title: Teste.no Business Capability Map
  type: CapabilityMap
  url: capabilities/teste-no-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/teste-no/plans/teste-no-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/teste-no-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/teste-no/asyncapi/teste-no-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/teste-no-webhooks.yml
- group: build
  href: https://artifacts.apis.io/teste-no/cli/teste-no-cli.yml
  title: ''
  type: CLI
  url: cli/teste-no-cli.yml
- group: design
  href: https://artifacts.apis.io/teste-no/conventions/teste-no-conventions.yml
  title: ''
  type: Conventions
  url: conventions/teste-no-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://teste.no/privacy
- group: auth
  href: https://artifacts.apis.io/teste-no/authentication/teste-no-authentication.yml
  title: ''
  type: Authentication
  url: authentication/teste-no-authentication.yml
- group: agent
  href: https://artifacts.apis.io/teste-no/llms/teste-no-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/teste-no-llms.txt
- group: auth
  href: https://artifacts.apis.io/teste-no/well-known/teste-no-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/teste-no-security.txt
- group: agent
  href: https://artifacts.apis.io/teste-no/well-known/teste-no-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/teste-no-well-known.yml
- group: other
  href: https://artifacts.apis.io/teste-no/hosts/teste-no-hosts.yml
  title: ''
  type: Hosts
  url: hosts/teste-no-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://teste.no/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://teste.no/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://teste.no/pricing
- group: start
  title: ''
  type: Login
  url: https://teste.no/login
- group: docs
  title: ''
  type: Documentation
  url: https://teste.no/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://teste.no/docs/getting-started
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.teste.no&quot;
- group: auth
  href: https://artifacts.apis.io/teste-no/security/teste-no-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/teste-no-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/teste-no/security/teste-no-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teste-no-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://teste.no/
created: '2026-11-26'
description: 'teste-no is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://teste.no/opengraph-image?c036ff39ae102c9e
json_schemas:
- name: PostApiTrpcRunTriggerallRequest
  property_count: 1
  slug: teste-no-post-api-trpc-run-triggerall-request
jsonld:
- class_count: 1
  name: Teste No Context
  property_count: 1
  slug: teste-no-context
layout: provider
modified: '2026-11-26'
name: Teste.no
nav: Providers
network: true
overview: 'Teste.no is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Monitoring, Testing, Security, Performance, and SEO.


  The Teste.no catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Teste.no''s developer surface includes CLI, authentication, pricing, documentation, getting-started guide, and 16 more developer resources.'
plans:
- name: Teste.no Plans Pricing
  plan_count: 4
  slug: teste-no-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Teste.no API Rules
  rule_count: 43
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 1
  slug: teste-no-rules
score:
  band: developing
  composite: 42.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 40.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.36
  coverage:
    artifact_dirs: 23
    catalog_earned: 48.5
    catalog_earned_first_party: 12.0
    catalog_gap: 66.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 30.2
    developer_ergonomics: 46.5
    discoverability: 66.1
    operational_transparency: 16.7
  previous_composite: 42.4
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
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Teste.no Authentication
  slug: teste-no-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Teste.no Domain Security
  slug: teste-no-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Teste.no Vulnerability Disclosure
  slug: teste-no-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: teste-no
tags:
- Monitoring
- Testing
- Security
- Performance
- SEO
- Accessibility
- E-Commerce
website: https://teste.no/
---
