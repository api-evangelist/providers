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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.verax.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.verax.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.verax.ai/docs/first-time-setup-wizard.md
- group: operate
  title: ''
  type: Support
  url: https://docs.verax.ai/docs/help-center.md
- group: company
  title: ''
  type: Blog
  url: https://www.verax.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.verax.ai/legals/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.verax.ai/legals/terms-conditions
- group: agent
  href: https://artifacts.apis.io/verax/llms/verax-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/verax-llms.txt
- group: auth
  href: https://artifacts.apis.io/verax/security/verax-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/verax-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/verax/terms/verax-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/verax-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/verax/privacy/verax-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/verax-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/verax/data-license/verax-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/verax-data-license.yml
created: '2026-07-17'
description: Verax AI is an enterprise AI security platform that gives organizations real-time visibility and control over how employees and agents use generative AI. Its flagship product, Verax Protect, discovers shadow AI usage across every LLM tool, enforces identity- and role-aware access policies, and applies content-aware data-loss prevention to stop sensitive data from leaking into ChatGPT, Claude, Gemini, Copilot and other AI services. Verax Control Center adds monitoring and governance for LLM-based products running in production. Verax deploys via an endpoint agent and integrates with Okta, Microsoft Entra ID and Google Workspace for identity. Founded in 2023 (Dallas, Tel Aviv, London) and backed by TQ Ventures, Seedcamp and others.
image: https://cdn.prod.website-files.com/67026e3b353ccf72c883418f/69aa8559eac925f4643caf24_Open%20Graph.jpg
layout: provider
modified: '2026-07-21'
name: Verax
nav: Providers
network: true
overview: 'Verax is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Security, AI Governance, Generative AI, and Data Loss Prevention.


  Verax''s developer surface includes documentation, getting-started guide, support, engineering blog, and 8 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 17.9
      score: 9.0
      weight: 0.15
    base: 16.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.33
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 15.3
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/verax/verax-2026-09-02T165704.png
security:
- kind: domain-security
  name: Verax Domain Security
  slug: verax-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: verax
tags:
- Company
- AI Security
- AI Governance
- Generative AI
- Data Loss Prevention
- Shadow AI
- LLM
- Enterprise Security
website: https://www.verax.ai
---
