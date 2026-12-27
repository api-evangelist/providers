---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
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
    idempotency: documented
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
  score: 34.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Machine Control Protocol (MCP) API for Tareno platform, documented at the reference page.
  name: Tareno MCP API
  slug: tareno-mcp-api
- baseURL: https://tareno.co
  baseurl_source: declared
  description: Tareno API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: Tareno API
  slug: tareno-co-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/tareno-co/plans/tareno-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tareno-co-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tareno-co/rules/tareno-co-rules.yml
  title: ''
  type: Spectral
  url: rules/tareno-co-rules.yml
- group: design
  href: https://artifacts.apis.io/tareno-co/json-ld/tareno-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tareno-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/tareno-co/vocabulary/tareno-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tareno-co-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tareno-co/data-model/tareno-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tareno-co-data-model.yml
- group: design
  href: https://artifacts.apis.io/tareno-co/conventions/tareno-co-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tareno-co-conventions.yml
- group: design
  href: https://artifacts.apis.io/tareno-co/conventions/tareno-co-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tareno-co-conventions.yml
- group: auth
  href: https://artifacts.apis.io/tareno-co/authentication/tareno-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tareno-co-authentication.yml
- group: design
  href: https://artifacts.apis.io/tareno-co/conformance/tareno-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tareno-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tareno-co/llms/tareno-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tareno-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/tareno-co/well-known/tareno-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tareno-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/tareno-co/hosts/tareno-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tareno-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/tareno-co/vendors/tareno-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tareno-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tareno.co/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://tareno.co/resources/help
- group: start
  title: ''
  type: SignUp
  url: https://tareno.co/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tareno.co/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://tareno.co/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://tareno.co/de/press
- group: docs
  title: ''
  type: Documentation
  url: https://tareno.co/docs
- group: company
  title: ''
  type: Blog
  url: https://tareno.co/resources/blog
- group: docs
  title: ''
  type: APIReference
  url: https://tareno.co/docs/mcp/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://tareno.co/docs/mcp
- group: auth
  href: https://artifacts.apis.io/tareno-co/security/tareno-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tareno-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tareno.co/
coverage:
  checked: '2026-11-26'
  detail: MCP endpoint https://tareno.co/api/mcp returns 401 Unauthorized, blocking contract discovery.
  evidence:
  - status: 401
    url: https://tareno.co/api/mcp
  reason: auth-required
  state: gated
created: '2026-11-26'
description: Tareno provides an AI‑powered social media operating system that helps creators and teams turn content ideas into published posts across multiple platforms. It offers features such as AI‑generated video clips, automated scheduling, multi‑platform publishing, content boards, approval workflows, AI‑driven hashtag generation, analytics, and integrations with popular tools. The platform aims to streamline content creation, repurposing, and performance tracking for creators, agencies, and small teams.
json_schemas:
- name: GetAnalyticsPlatformResponse
  property_count: 5
  slug: tareno-co-get-analytics-platform-response
- name: GetApiExternalMeResponse
  property_count: 6
  slug: tareno-co-get-api-external-me-response
- name: GetApiExternalPostsResponse
  property_count: 7
  slug: tareno-co-get-api-external-posts-response
- name: PostApiExternalPublishRequest
  property_count: 7
  slug: tareno-co-post-api-external-publish-request
- name: PostApiExternalPublishResponse
  property_count: 5
  slug: tareno-co-post-api-external-publish-response
- name: PostPublishRequest
  property_count: 7
  slug: tareno-co-post-publish-request
jsonld:
- class_count: 40
  name: Tareno Co Context
  property_count: 58
  slug: tareno-co-context
layout: provider
modified: '2026-11-26'
name: Tareno
nav: Providers
network: true
overview: 'Tareno is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Social Media, Automation, Content Management, and Software-as-a-Service.


  The Tareno catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tareno''s developer surface includes authentication, support, signup flow, pricing, documentation, engineering blog, API reference, and 18 more developer resources.'
plans:
- name: Tareno Plans Pricing
  plan_count: 4
  slug: tareno-co-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Tareno API Rules
  rule_count: 48
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 3
  slug: tareno-co-rules
score:
  band: developing
  composite: 40.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 39.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.35
  coverage:
    artifact_dirs: 21
    catalog_earned: 67.8
    catalog_earned_first_party: 12.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 30.1
    developer_ergonomics: 46.5
    discoverability: 62.5
    operational_transparency: 0.0
  previous_composite: 40.3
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
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Tareno Authentication
  slug: tareno-co-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Tareno Domain Security
  slug: tareno-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tareno-co
tags:
- Artificial Intelligence
- Social Media
- Automation
- Content Management
- Software-as-a-Service
website: https://tareno.co/
---
