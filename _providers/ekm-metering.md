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
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/ekm-metering/plans/ekm-metering-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ekm-metering-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/ekm-metering/authentication/ekm-metering-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ekm-metering-authentication.yml
- group: agent
  href: https://artifacts.apis.io/ekm-metering/llms/ekm-metering-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ekm-metering-llms.txt
- group: agent
  href: https://artifacts.apis.io/ekm-metering/well-known/ekm-metering-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ekm-metering-well-known.yml
- group: other
  href: https://artifacts.apis.io/ekm-metering/hosts/ekm-metering-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ekm-metering-hosts.yml
- group: other
  href: https://artifacts.apis.io/ekm-metering/vendors/ekm-metering-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ekm-metering-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.ekmmetering.com/support/home
- group: company
  title: ''
  type: Newsroom
  url: https://www.ekmmetering.com/blogs/news
- group: start
  title: ''
  type: GettingStarted
  url: https://help.ekmmetering.com/support/solutions/articles/6000256939-ekm-push3-installation-and-setup
- group: docs
  title: ''
  type: Documentation
  url: https://help.ekmmetering.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ekmmetering
- group: auth
  href: https://artifacts.apis.io/ekm-metering/security/ekm-metering-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ekm-metering-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ekmmetering.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://documents.ekmmetering.com/api-docs/?shell
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ekmmetering.com/pages/policy-information
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ekmmetering.com/policies/terms-of-service
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://www.ekmmetering.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: EKM Metering Inc. provides submetering solutions for residential, commercial, and industrial customers, offering low‑cost electricity, water, and gas meters with free cloud data access and an Open API. Their products include remote‑readable kWh meters, water and gas meters, and a cloud platform for real‑time monitoring, reporting, and billing, all without recurring fees.
image: https://www.ekmmetering.com/cdn/shop/files/Old-Website-Banner-Logo-White_1204x630.png?v=1613701942
json_schemas:
- name: DeleteApiTriggerResponse
  property_count: 1
  slug: ekm-metering-delete-api-trigger-response
- name: GetApiTriggerResponse
  property_count: 2
  slug: ekm-metering-get-api-trigger-response
- name: GetResponse
  property_count: 4
  slug: ekm-metering-get-response
- name: PostSendcommandResponse
  property_count: 3
  slug: ekm-metering-post-sendcommand-response
- name: PutApiTriggerResponse
  property_count: 1
  slug: ekm-metering-put-api-trigger-response
jsonld:
- class_count: 5
  name: Ekm Metering Context
  property_count: 9
  slug: ekm-metering-context
layout: provider
modified: '2026-11-16'
name: EKM Metering Inc.
nav: Providers
network: true
overview: 'EKM Metering Inc. is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Submetering, IoT, Energy, and Utilities.


  The EKM Metering Inc. catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  EKM Metering Inc.''s developer surface includes authentication, support, getting-started guide, documentation, and 12 more developer resources.'
plans:
- name: EKM Metering Inc. Plans Pricing
  plan_count: 1
  slug: ekm-metering-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: EKM Metering Inc. API Rules
  rule_count: 42
  severity_counts:
    error: 37
    hint: 0
    info: 2
    warn: 3
  slug: ekm-metering-rules
score:
  band: thin
  composite: 26.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 13.2
      score: 18.4
      weight: 0.15
    base: 25.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.66
  coverage:
    artifact_dirs: 20
    catalog_earned: 47.5
    catalog_earned_first_party: 8.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 13.6
    contract_quality: 14.7
    developer_ergonomics: 37.2
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 26.7
  provenance:
    conformance: unknown
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: EKM Metering Inc. Authentication
  slug: ekm-metering-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: EKM Metering Inc. Domain Security
  slug: ekm-metering-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ekm-metering
tags:
- Company
- Submetering
- IoT
- Energy
- Utilities
- Cloud
website: https://www.ekmmetering.com/
---
