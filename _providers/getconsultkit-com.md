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
  band: agent-aware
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
    error_semantics: derived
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
  score: 19.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: ConsultKit REST API providing consulting workflow endpoints.
  name: ConsultKit API
  slug: consultkit-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/getconsultkit-com/rules/getconsultkit-com-rules.yml
  title: ''
  type: Spectral
  url: rules/getconsultkit-com-rules.yml
- group: design
  href: https://artifacts.apis.io/getconsultkit-com/json-ld/getconsultkit-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getconsultkit-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/getconsultkit-com/vocabulary/getconsultkit-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getconsultkit-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/getconsultkit-com/conformance/getconsultkit-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getconsultkit-com-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/getconsultkit-com/plans/getconsultkit-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getconsultkit-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getconsultkit-com/data-model/getconsultkit-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getconsultkit-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/getconsultkit-com/errors/getconsultkit-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getconsultkit-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/getconsultkit-com/llms/getconsultkit-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getconsultkit-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/getconsultkit-com/well-known/getconsultkit-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getconsultkit-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getconsultkit-com/hosts/getconsultkit-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getconsultkit-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getconsultkit-com/vendors/getconsultkit-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getconsultkit-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getconsultkit.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getconsultkit.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://getconsultkit.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://getconsultkit.com/blog
- group: auth
  href: https://artifacts.apis.io/getconsultkit-com/security/getconsultkit-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getconsultkit-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getconsultkit.com/
created: '2026-11-09'
description: ConsultKit is a growth system for independent consultants, helping them build a consistent consulting pipeline. It offers tools to clarify projects, testify outcomes, and referee referrals, enabling consultants to get clear, earn referrals, and prove their work. The platform includes a free trial and integrates with a web app for managing consulting workflows.
image: https://getconsultkit.com/og-home.png
jsonld:
- class_count: 58
  name: Getconsultkit Com Context
  property_count: 112
  slug: getconsultkit-com-context
layout: provider
modified: '2026-11-09'
name: ConsultKit
nav: Providers
network: true
overview: 'ConsultKit publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Consulting, Productivity, Referrals, Software-as-a-Service, and Platform.


  The ConsultKit catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ConsultKit''s developer surface includes pricing, engineering blog, and 15 more developer resources.'
plans:
- name: ConsultKit Plans Pricing
  plan_count: 12
  slug: getconsultkit-com-plans-pricing
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: ConsultKit API Rules
  rule_count: 49
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 9
  slug: getconsultkit-com-rules
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 25.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.01
  coverage:
    artifact_dirs: 18
    catalog_earned: 65.8
    catalog_earned_first_party: 12.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 17.5
    developer_ergonomics: 2.3
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 25.0
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/getconsultkit-com/getconsultkit-com-2026-12-08T212023.png
security:
- kind: domain-security
  name: ConsultKit Domain Security
  slug: getconsultkit-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getconsultkit-com
tags:
- Consulting
- Productivity
- Referrals
- Software-as-a-Service
- Platform
website: https://getconsultkit.com/
---
