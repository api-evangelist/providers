---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Personalised AI augmentation platform API
  name: Talent Augmentation OS API
  slug: talent-augmentation-os-api
- description: 'Personalised AI augmentation: hosted edition'
  name: Talent Augmentation OS Api API
  slug: talent-augmentation-os-api-api
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/taoshq-com/plans/taoshq-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/taoshq-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/taoshq-com/rules/taoshq-com-rules.yml
  title: ''
  type: Spectral
  url: rules/taoshq-com-rules.yml
- group: design
  href: https://artifacts.apis.io/taoshq-com/json-ld/taoshq-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/taoshq-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/taoshq-com/vocabulary/taoshq-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/taoshq-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/taoshq-com/data-model/taoshq-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/taoshq-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/taoshq-com/errors/taoshq-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/taoshq-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/taoshq-com/conformance/taoshq-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/taoshq-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/taoshq-com/llms/taoshq-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/taoshq-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/taoshq-com/well-known/taoshq-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/taoshq-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/taoshq-com/hosts/taoshq-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/taoshq-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/taoshq-com/vendors/taoshq-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/taoshq-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://taoshq.com/login
- group: auth
  href: https://artifacts.apis.io/taoshq-com/security/taoshq-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taoshq-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://taoshq.com/
- group: docs
  title: ''
  type: Documentation
  url: https://taoshq.com/learn
- group: commercial
  title: ''
  type: Pricing
  url: https://taoshq.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://taoshq.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://taoshq.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://taoshq.com/contact
created: '2026-11-26'
description: TAOS (Talent Augmentation OS) provides an AI‑driven platform that helps knowledge workers improve their skills and productivity. By connecting to large language models, TAOS offers coaching, augmentation, and protection layers that guide users through tasks, preserve skill development, and prevent over‑reliance on AI. The service includes a hosted web app, local install options, and an MCP endpoint, all designed to integrate with existing workflows while maintaining data privacy and compliance.
image: https://taoshq.com/static/gen/og.jpg?v=e3efdc06-1795078611
json_schemas:
- name: Body_email_start_auth_email_start_post
  property_count: 3
  slug: taoshq-com-body-email-start-auth-email-start-post
- name: Body_email_verify_auth_email_verify_post
  property_count: 1
  slug: taoshq-com-body-email-verify-auth-email-verify-post
- name: Body_reviewer_sign_in_auth_reviewer_post
  property_count: 3
  slug: taoshq-com-body-reviewer-sign-in-auth-reviewer-post
jsonld:
- class_count: 5
  name: Taoshq Com Context
  property_count: 11
  slug: taoshq-com-context
layout: provider
modified: '2026-11-26'
name: TAOS
nav: Providers
network: true
overview: 'TAOS publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Talent Augmentation OS Api API, and 1 more. Tagged areas include Artificial Intelligence, Talent Augmentation, Productivity, Knowledge Workers, and Platform.


  The TAOS catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TAOS''s developer surface includes documentation, pricing, support, and 16 more developer resources.'
plans:
- name: TAOS Plans Pricing
  plan_count: 3
  slug: taoshq-com-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: TAOS API Rules
  rule_count: 35
  severity_counts:
    error: 30
    hint: 0
    info: 2
    warn: 3
  slug: taoshq-com-rules
score:
  band: developing
  composite: 40.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.56
  coverage:
    artifact_dirs: 19
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 60.3
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 40.6
  provenance:
    conformance: first-party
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
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: TAOS Domain Security
  slug: taoshq-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: taoshq-com
tags:
- Artificial Intelligence
- Talent Augmentation
- Productivity
- Knowledge Workers
- Platform
website: https://taoshq.com/
---
