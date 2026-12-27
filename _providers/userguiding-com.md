---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
api_count: 1
apis:
- baseURL: https://user.userguiding.com
  baseurl_source: declared
  description: UserGuiding API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: UserGuiding API
  slug: userguiding-com-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/userguiding-com/capabilities/userguiding-com-capability-edges.yml
  title: UserGuiding Business Capability Map
  type: CapabilityMap
  url: capabilities/userguiding-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/userguiding-com/plans/userguiding-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/userguiding-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/userguiding-com/rules/userguiding-com-rules.yml
  title: ''
  type: Spectral
  url: rules/userguiding-com-rules.yml
- group: design
  href: https://artifacts.apis.io/userguiding-com/json-ld/userguiding-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/userguiding-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/userguiding-com/vocabulary/userguiding-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/userguiding-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/userguiding-com/data-model/userguiding-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/userguiding-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/userguiding-com/conformance/userguiding-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/userguiding-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/userguiding-com/llms/userguiding-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/userguiding-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/userguiding-com/well-known/userguiding-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/userguiding-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/userguiding-com/hosts/userguiding-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/userguiding-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/userguiding-com/vendors/userguiding-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/userguiding-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://userguiding.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://help.userguiding.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.userguiding.com/
- group: operate
  title: ''
  type: Roadmap
  url: https://userguiding.com/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://userguiding.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://userguiding.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://userguiding.com/blog-category/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://userguiding.com/blog/release-notes
- group: company
  title: ''
  type: Blog
  url: https://userguiding.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://developers.userguiding.com/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://userguiding.com/onboarding-checklists
- group: docs
  title: ''
  type: Documentation
  url: https://developers.userguiding.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/userguiding
- group: auth
  href: https://artifacts.apis.io/userguiding-com/security/userguiding-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/userguiding-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/userguiding-com/security/userguiding-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/userguiding-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://userguiding.com/
created: '2026-11-27'
description: UserGuiding offers an all‑in‑one product adoption platform that enables product teams to build in‑app onboarding flows, feature adoption campaigns, self‑service help, and analytics without coding. The service includes tools such as product tours, tooltips, hotspots, surveys, segmentation, and an AI assistant, and integrates with existing tech stacks. It targets SaaS and other web‑based product companies seeking to improve user activation, reduce support load, and drive revenue expansion.
json_schemas:
- name: GetPublicUserUseridResponse
  property_count: 3
  slug: userguiding-com-get-public-user-userid-response
- name: PostPublicUserUseridResetHistoryResponse
  property_count: 58
  slug: userguiding-com-post-public-user-userid-reset-history-response
- name: PutPublicUserUseridRequest
  property_count: 2
  slug: userguiding-com-put-public-user-userid-request
- name: PutPublicUserUseridResponse
  property_count: 3
  slug: userguiding-com-put-public-user-userid-response
jsonld:
- class_count: 4
  name: Userguiding Com Context
  property_count: 58
  slug: userguiding-com-context
layout: provider
modified: '2026-11-27'
name: UserGuiding
nav: Providers
network: true
overview: 'UserGuiding is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Product Adoption, Analytics, Knowledge Base, AI Assistant, and Security.


  The UserGuiding catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  UserGuiding''s developer surface includes support, pricing, changelog, engineering blog, API reference, getting-started guide, documentation, and 20 more developer resources.'
plans:
- name: UserGuiding Plans Pricing
  plan_count: 2
  slug: userguiding-com-plans-pricing
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: UserGuiding API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: userguiding-com-rules
score:
  band: developing
  composite: 40.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 17.9
      score: 25.6
      weight: 0.15
    base: 39.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.81
  coverage:
    artifact_dirs: 20
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 35.6
    contract_quality: 26.1
    developer_ergonomics: 34.9
    discoverability: 71.4
    operational_transparency: 38.1
  previous_composite: 40.8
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
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: UserGuiding Domain Security
  slug: userguiding-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: UserGuiding Trust Center
  slug: userguiding-com-trust-center
  summary_line: trust center published
slug: userguiding-com
tags:
- Product Adoption
- Analytics
- Knowledge Base
- AI Assistant
- Security
- Integration
website: https://userguiding.com/
---
