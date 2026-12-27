---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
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
- description: Deskbird provides a workplace management platform; API documentation is available at the developer portal.
  name: Deskbird API
  slug: deskbird-api-2
- baseURL: https://connect.deskbird.com
  baseurl_source: declared
  description: Deskbird API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-30); not the provider's own document.
  name: Deskbird API
  slug: deskbird-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/deskbird/capabilities/deskbird-capability-edges.yml
  title: Deskbird Business Capability Map
  type: CapabilityMap
  url: capabilities/deskbird-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/deskbird/plans/deskbird-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/deskbird-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/deskbird/rules/deskbird-rules.yml
  title: ''
  type: Spectral
  url: rules/deskbird-rules.yml
- group: design
  href: https://artifacts.apis.io/deskbird/json-ld/deskbird-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/deskbird-context.jsonld
- group: design
  href: https://artifacts.apis.io/deskbird/vocabulary/deskbird-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/deskbird-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/deskbird/data-model/deskbird-data-model.yml
  title: ''
  type: DataModel
  url: data-model/deskbird-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.deskbird.com/
- group: auth
  href: https://artifacts.apis.io/deskbird/authentication/deskbird-authentication.yml
  title: ''
  type: Authentication
  url: authentication/deskbird-authentication.yml
- group: design
  href: https://artifacts.apis.io/deskbird/conformance/deskbird-conformance.yml
  title: ''
  type: Conformance
  url: conformance/deskbird-conformance.yml
- group: agent
  href: https://artifacts.apis.io/deskbird/llms/deskbird-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/deskbird-llms.txt
- group: agent
  href: https://artifacts.apis.io/deskbird/well-known/deskbird-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/deskbird-well-known.yml
- group: other
  href: https://artifacts.apis.io/deskbird/hosts/deskbird-hosts.yml
  title: ''
  type: Hosts
  url: hosts/deskbird-hosts.yml
- group: other
  href: https://artifacts.apis.io/deskbird/vendors/deskbird-vendors.yml
  title: ''
  type: Vendors
  url: vendors/deskbird-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.deskbird.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://help.deskbird.com/hc/en-us
- group: auth
  title: ''
  type: Security
  url: https://www.deskbird.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.deskbird.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.deskbird.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.deskbird.com/press
- group: company
  title: ''
  type: Blog
  url: https://www.deskbird.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://developer.deskbird.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/deskbird
- group: auth
  href: https://artifacts.apis.io/deskbird/security/deskbird-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/deskbird-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/deskbird/security/deskbird-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deskbird-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.deskbird.com
coverage:
  checked: '2026-11-30'
  detail: Developer portal exists but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract was found.
  evidence:
  - status: 404
    url: https://api.deskbird.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: Deskbird provides an all‑in‑one workplace management platform that streamlines desk booking, space planning, workforce scheduling, and workplace automation. Founded in 2020, the company helps organisations master hybrid work, optimise office utilisation, and ensure compliance and security across their facilities. Its mission is to shape the future of work by enabling companies to create environments where people and performance thrive together.
image: https://www.deskbird.com/page-assets/9bd9f1c37658e63a224a5d938a3a63be296b4f7304b29bbb7a8222db80994ea4.webp
json_schemas:
- name: GetResponse
  property_count: 1
  slug: deskbird-get-response
- name: PostMcpResponse
  property_count: 2
  slug: deskbird-post-mcp-response
jsonld:
- class_count: 2
  name: Deskbird Context
  property_count: 1
  slug: deskbird-context
layout: provider
modified: '2026-11-30'
name: Deskbird
nav: Providers
network: true
overview: 'Deskbird is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Workplace, Booking, Space Planning, Hybrid Work, and Automation.


  The Deskbird catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Deskbird''s developer surface includes authentication, support, pricing, engineering blog, documentation, and 20 more developer resources.'
plans:
- name: Deskbird Plans Pricing
  plan_count: 1
  slug: deskbird-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Deskbird API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: deskbird-rules
score:
  band: thin
  composite: 34.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    base: 32.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.42
  coverage:
    artifact_dirs: 22
    catalog_earned: 59.8
    catalog_earned_first_party: 8.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.4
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
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Deskbird Authentication
  slug: deskbird-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Deskbird Domain Security
  slug: deskbird-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Deskbird Trust Center
  slug: deskbird-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: deskbird
tags:
- Workplace
- Booking
- Space Planning
- Hybrid Work
- Automation
website: https://www.deskbird.com
---
