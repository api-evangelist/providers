---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    agent_skills: documented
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
    event_surface_described: documented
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
  score: 20.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: FormBuilder public REST API for creating accounts, forms, and handling responses.
  name: FormBuilder API
  slug: formbuilder-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/formbuilder-com/plans/formbuilder-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/formbuilder-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/formbuilder-com/rules/formbuilder-com-rules.yml
  title: ''
  type: Spectral
  url: rules/formbuilder-com-rules.yml
- group: design
  href: https://artifacts.apis.io/formbuilder-com/json-ld/formbuilder-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/formbuilder-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/formbuilder-com/vocabulary/formbuilder-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/formbuilder-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/formbuilder-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/formbuilder-com/data-model/formbuilder-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/formbuilder-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/formbuilder-com/changelog/formbuilder-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/formbuilder-com-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://formbuilder.com/security/
- group: design
  href: https://artifacts.apis.io/formbuilder-com/errors/formbuilder-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/formbuilder-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/formbuilder-com/conformance/formbuilder-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/formbuilder-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/formbuilder-com/llms/formbuilder-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/formbuilder-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/formbuilder-com/well-known/formbuilder-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/formbuilder-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/formbuilder-com/hosts/formbuilder-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/formbuilder-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/formbuilder-com/vendors/formbuilder-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/formbuilder-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://formbuilder.com/help/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://formbuilder.com/terms
- group: operate
  title: ''
  type: Support
  url: https://formbuilder.com/help
- group: operate
  title: ''
  type: StatusPage
  url: https://formbuilder.com/status
- group: auth
  title: ''
  type: Security
  url: https://formbuilder.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://formbuilder.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://formbuilder.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://formbuilder.com/news
- group: start
  title: ''
  type: DeveloperPortal
  url: https://formbuilder.com/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://formbuilder.com/changelog/
- group: company
  title: ''
  type: Blog
  url: https://formbuilder.com/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://formbuilder.com/developers/
- group: auth
  href: https://artifacts.apis.io/formbuilder-com/security/formbuilder-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/formbuilder-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/formbuilder-com/security/formbuilder-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/formbuilder-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://formbuilder.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://formbuilder.com/openapi.json
  - status: null
    url: https://api.formbuilder.com/openapi.json
  - status: 401
    url: https://api.formbuilder.com/mcp
  - status: 200
    url: https://formbuilder.com/
  reason: partner-login
  state: gated
created: '2026-11-08'
description: FormBuilder provides a free online form builder platform that enables users to create, customize, and publish forms quickly. It offers AI‑generated forms, over 550 templates, conditional logic, Stripe payment integration, and a free plan with no credit‑card requirement. The service targets businesses and individuals needing client inquiries, registrations, feedback, or any data collection, emphasizing ease of use and rapid deployment.
image: https://formbuilder.com/images/og-default.jpg
jsonld:
- class_count: 4
  name: Formbuilder Com Context
  property_count: 20
  slug: formbuilder-com-context
layout: provider
modified: '2026-11-08'
name: FormBuilder
nav: Providers
network: true
overview: 'FormBuilder publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 1 API. Tagged areas include Company, Form Builder, Online Forms, No-Code, and Artificial Intelligence.


  The FormBuilder catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FormBuilder''s developer surface includes changelog, support, pricing, engineering blog, API reference, and 24 more developer resources.'
plans:
- name: FormBuilder Plans Pricing
  plan_count: 3
  slug: formbuilder-com-plans-pricing
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: FormBuilder API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: formbuilder-com-rules
score:
  band: thin
  composite: 37.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 15.1
      score: 27.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.59
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 12.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 10.4
    developer_ergonomics: 25.0
    discoverability: 75.0
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.6
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/formbuilder-com/formbuilder-com-2026-12-08T210455.png
security:
- kind: domain-security
  name: FormBuilder Domain Security
  slug: formbuilder-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: FormBuilder Trust Center
  slug: formbuilder-com-trust-center
  summary_line: SOC 2, HIPAA, GDPR
skill_count: 1
skills:
- name: formbuilder-com-create-and-publish-form
  slug: formbuilder-com-create-and-publish-form
  url: https://artifacts.apis.io/formbuilder-com/skills/formbuilder-com-create-and-publish-form.md
slug: formbuilder-com
tags:
- Company
- Form Builder
- Online Forms
- No-Code
- Artificial Intelligence
website: https://formbuilder.com/
---
