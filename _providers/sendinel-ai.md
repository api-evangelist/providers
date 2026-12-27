---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    idempotency: derived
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
  score: 19.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Sendinel public REST API
  name: Sendinel API
  slug: sendinel-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/sendinel-ai/rules/sendinel-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/sendinel-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/sendinel-ai/json-ld/sendinel-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sendinel-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/sendinel-ai/vocabulary/sendinel-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sendinel-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sendinel-ai/conventions/sendinel-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/sendinel-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/sendinel-ai/conventions/sendinel-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sendinel-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/sendinel-ai/conformance/sendinel-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sendinel-ai-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/sendinel-ai/plans/sendinel-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sendinel-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sendinel-ai/data-model/sendinel-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sendinel-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/sendinel-ai/changelog/sendinel-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sendinel-ai-changelog.yml
- group: auth
  href: https://artifacts.apis.io/sendinel-ai/security/sendinel-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/sendinel-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sendinel-ai/authentication/sendinel-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sendinel-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/sendinel-ai/errors/sendinel-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sendinel-ai-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/sendinel-ai/llms/sendinel-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sendinel-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/sendinel-ai/well-known/sendinel-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sendinel-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/sendinel-ai/hosts/sendinel-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sendinel-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/sendinel-ai/vendors/sendinel-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sendinel-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sendinel.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sendinel.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://sendinel.ai/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://sendinel.ai/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://sendinel.ai/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://sendinel.ai/developer
- group: auth
  href: https://artifacts.apis.io/sendinel-ai/security/sendinel-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sendinel-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sendinel-ai/security/sendinel-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sendinel-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sendinel.ai/
created: '2026-11-24'
description: Sendinel provides an AI‑powered email operations platform that lets developers and marketers run email campaigns, transactional sends, and analytics through a unified control plane. It integrates with major email providers such as SendGrid, Mailgun, SES, and Postmark, adding AI‑driven content creation, audience segmentation, and audit‑grade traceability. The service offers a free tier with no credit‑card required, and paid plans for larger teams, emphasizing compliance, deliverability monitoring, and easy migration from existing tools.
image: https://sendinel.ai/logo.png
jsonld:
- class_count: 20
  name: Sendinel Ai Context
  property_count: 110
  slug: sendinel-ai-context
layout: provider
modified: '2026-11-24'
name: Sendinel
nav: Providers
network: true
overview: 'Sendinel publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Email, Artificial Intelligence, Marketing, Automation, and Software-as-a-Service.


  The Sendinel catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sendinel''s developer surface includes changelog, authentication, pricing, getting-started guide, API reference, and 20 more developer resources.'
plans:
- name: Sendinel Plans Pricing
  plan_count: 4
  slug: sendinel-ai-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Sendinel API Rules
  rule_count: 54
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 10
  slug: sendinel-ai-rules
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
    - against: peer mean
      contribution: 6.51
      facet: upsert
      mean: 7.06
      score: 72.2
      weight: 0.1
    base: 33.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.41
  coverage:
    artifact_dirs: 20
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
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.4
  provenance:
    conformance: derived
    mcp: derived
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
    applies: true
    score: 72.2
security:
- kind: authentication
  name: Sendinel Authentication
  slug: sendinel-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Sendinel Domain Security
  slug: sendinel-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sendinel Vulnerability Disclosure
  slug: sendinel-ai-vulnerability-disclosure
  summary_line: no policy recorded
slug: sendinel-ai
tags:
- Email
- Artificial Intelligence
- Marketing
- Automation
- Software-as-a-Service
website: https://sendinel.ai/
---
