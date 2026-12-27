---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    pagination_ratio: partial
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
  score: 19.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 38
  human_in_the_loop: 0
  name: Fermyon Technologies Agentic Access
  operation_count: 62
  slug: fermyontechnologies-agentic-access
  summary_line: 62 operations · 38 acting
api_count: 1
apis:
- baseURL: https://api.fermyon.com
  baseurl_source: declared
  description: Fermyon Cloud API for managing cloud resources
  name: Fermyon Cloud API
  slug: fermyon-cloud-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/fermyontechnologies/agentic-access/fermyontechnologies-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fermyontechnologies-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/fermyontechnologies/plans/fermyontechnologies-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fermyontechnologies-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fermyontechnologies/rules/fermyontechnologies-rules.yml
  title: ''
  type: Spectral
  url: rules/fermyontechnologies-rules.yml
- group: design
  href: https://artifacts.apis.io/fermyontechnologies/json-ld/fermyontechnologies-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fermyontechnologies-context.jsonld
- group: design
  href: https://artifacts.apis.io/fermyontechnologies/vocabulary/fermyontechnologies-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fermyontechnologies-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fermyontechnologies/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fermyontechnologies/data-model/fermyontechnologies-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fermyontechnologies-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://www.akamai.com/site/en/documents/corporate/2024/security-research-agreement.pdf
- group: design
  href: https://artifacts.apis.io/fermyontechnologies/conformance/fermyontechnologies-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fermyontechnologies-conformance.yml
- group: auth
  href: https://artifacts.apis.io/fermyontechnologies/well-known/fermyontechnologies-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fermyontechnologies-security.txt
- group: agent
  href: https://artifacts.apis.io/fermyontechnologies/well-known/fermyontechnologies-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fermyontechnologies-well-known.yml
- group: other
  href: https://artifacts.apis.io/fermyontechnologies/hosts/fermyontechnologies-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fermyontechnologies-hosts.yml
- group: other
  href: https://artifacts.apis.io/fermyontechnologies/vendors/fermyontechnologies-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fermyontechnologies-vendors.yml
- group: build
  href: https://artifacts.apis.io/fermyontechnologies/packages/fermyontechnologies-packages.yml
  title: ''
  type: SDKs
  url: packages/fermyontechnologies-packages.yml
- group: build
  href: https://artifacts.apis.io/fermyontechnologies/packages/fermyontechnologies-packages.yml
  title: ''
  type: Packages
  url: packages/fermyontechnologies-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.fermyon.com/bartholomew/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://developer.fermyon.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fermyon
- group: auth
  href: https://artifacts.apis.io/fermyontechnologies/authentication/fermyontechnologies-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fermyontechnologies-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fermyontechnologies/security/fermyontechnologies-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fermyontechnologies-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fermyontechnologies/security/fermyontechnologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fermyontechnologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fermyon.com
created: '2026-12-01'
description: Fermyon Technologies builds cloud‑native WebAssembly platforms and tools. The company offers the Spin framework for developing Wasm applications, SpinKube for Kubernetes deployments, and Fermyon Cloud for server‑less Wasm functions on Akamai’s edge. It contributes open‑source projects such as Helm, Brigade, and Krustlet, and provides extensive developer documentation, quickstarts, and community resources. Fermyon aims to simplify building, deploying, and operating high‑performance micro‑services using WebAssembly.
json_schemas:
- name: AppItem
  property_count: 12
  slug: fermyontechnologies-app-item
- name: AppRequestCountItem
  property_count: 6
  slug: fermyontechnologies-app-request-count-item
- name: ChannelItem
  property_count: 12
  slug: fermyontechnologies-channel-item
- name: DomainItem
  property_count: 5
  slug: fermyontechnologies-domain-item
- name: PatchChannelCommand
  property_count: 6
  slug: fermyontechnologies-patch-channel-command
- name: PersonalAccessTokenItemPage
  property_count: 5
  slug: fermyontechnologies-personal-access-token-item-page
jsonld:
- class_count: 73
  name: Fermyontechnologies Context
  property_count: 94
  slug: fermyontechnologies-context
layout: provider
modified: '2026-12-01'
name: Fermyon Technologies
nav: Providers
network: true
overview: 'Fermyon Technologies is listed with 1 API on the [APIs.io](https://apis.io/) network: Fermyon Cloud API. Tagged areas include Company.


  The Fermyon Technologies catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fermyon Technologies'' developer surface includes getting-started guide, documentation, authentication, and 19 more developer resources.'
plans:
- name: Fermyon Technologies Plans Pricing
  plan_count: 1
  slug: fermyontechnologies-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Fermyon Technologies API Rules
  rule_count: 36
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 3
  slug: fermyontechnologies-rules
score:
  band: thin
  composite: 37.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.02
  coverage:
    artifact_dirs: 19
    catalog_earned: 63.8
    catalog_earned_first_party: 8.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 51.9
    developer_ergonomics: 45.8
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Fermyon Technologies Authentication
  slug: fermyontechnologies-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Fermyon Technologies Domain Security
  slug: fermyontechnologies-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Fermyon Technologies Vulnerability Disclosure
  slug: fermyontechnologies-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: fermyontechnologies
tags:
- Company
website: https://www.fermyon.com
---
