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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/eidostack/plans/eidostack-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/eidostack-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/eidostack/hosts/eidostack-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eidostack-hosts.yml
- group: other
  href: https://artifacts.apis.io/eidostack/vendors/eidostack-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eidostack-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://eidostack.com/security
- group: auth
  href: https://artifacts.apis.io/eidostack/security/eidostack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eidostack-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eidostack.com/
- group: docs
  title: ''
  type: Documentation
  url: https://eidostack.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://eidostack.com/docs/getting-started/introduction
- group: operate
  title: ''
  type: Support
  url: https://eidostack.com/contact
- group: company
  title: ''
  type: Blog
  url: https://eidostack.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://eidostack.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eidostack.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eidostack.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://app.eidostack.com/signup
- group: commercial
  href: https://artifacts.apis.io/eidostack/terms/eidostack-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eidostack-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eidostack/privacy/eidostack-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eidostack-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/eidostack/eligibility/eidostack-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/eidostack-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/eidostack/ai-preferences/eidostack-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/eidostack-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/eidostack/data-license/eidostack-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/eidostack-data-license.yml
coverage:
  checked: '2026-10-16'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://eidostack.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-16'
description: EidoStack provides an AI model evaluation workspace that lets developers compare, test, and analyze large language models across providers. The platform offers side‑by‑side quality, cost, token, and context comparisons, enabling informed decisions before production deployment. Features include free tier testing, secure API key handling, detailed analytics, and tools for prompt regression, model benchmarking, and workflow integration across multiple AI providers.
image: https://eidostack.com/social/eidostack-bluesky-header.png
layout: provider
modified: '2026-10-16'
name: EidoStack
nav: Providers
network: true
overview: 'EidoStack is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Model Evaluation, Platform, and Software-as-a-Service.


  EidoStack''s developer surface includes documentation, getting-started guide, support, engineering blog, pricing, signup flow, and 13 more developer resources.'
plans:
- name: EidoStack Plans Pricing
  plan_count: 2
  slug: eidostack-plans-pricing
random_paper: 31
score:
  band: emerging
  composite: 24.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 24.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.05
  coverage:
    artifact_dirs: 15
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 62.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 24.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/eidostack/eidostack-2026-11-03T131331.png
security:
- kind: domain-security
  name: EidoStack Domain Security
  slug: eidostack-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: eidostack
tags:
- Company
- Artificial Intelligence
- Model Evaluation
- Platform
- Software-as-a-Service
website: https://eidostack.com/
---
