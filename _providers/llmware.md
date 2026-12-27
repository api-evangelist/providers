---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/llmware/hosts/llmware-hosts.yml
  title: ''
  type: Hosts
  url: hosts/llmware-hosts.yml
- group: auth
  href: https://artifacts.apis.io/llmware/security/llmware-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/llmware-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://llmware.ai/
- group: operate
  title: ''
  type: Support
  url: https://llmware.ai/contact-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/llmware-ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://llmware.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://llmware.ai/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/llmware/terms/llmware-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/llmware-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/llmware/privacy/llmware-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/llmware-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/llmware/eligibility/llmware-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/llmware-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/llmware/ai-preferences/llmware-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/llmware-ai-preferences.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://llmware.ai/
  reason: no-developer-program
  state: none
created: '2026-10-21'
description: LLMWare AI provides a private, on‑premise AI workflow engine for enterprises, enabling complex multi‑step AI agent workflows without cloud dependencies. With over 250 models, it supports document processing, data analysis, vision tasks, and automation across CPUs, GPUs and NPUs. The platform emphasizes data security, no token costs, and no coding required, targeting large organizations seeking secure, scalable AI solutions.
image: https://framerusercontent.com/assets/23wYSDFvfVgijx9jM1Roq3r1qHQ.png
layout: provider
modified: '2026-10-21'
name: Llmware
nav: Providers
network: true
overview: 'Llmware is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Enterprise, Workflows, Private, and LLM.


  Llmware''s developer surface includes support and 10 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 12.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.43
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/llmware/llmware-2026-11-03T135016.png
security:
- kind: domain-security
  name: Llmware Domain Security
  slug: llmware-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: llmware
tags:
- Artificial Intelligence
- Enterprise
- Workflows
- Private
- LLM
website: https://llmware.ai/
---
