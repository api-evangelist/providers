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
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/built-ai/llms/built-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/built-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/built-ai/hosts/built-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/built-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/built-ai/vendors/built-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/built-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/built-ai/security/built-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/built-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.builtai.co/
- group: docs
  title: ''
  type: Documentation
  url: https://builtai.co/
- group: commercial
  title: ''
  type: Pricing
  url: https://builtai.co/pricing.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://builtai.co/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://builtai.co/privacy.html
- group: company
  title: ''
  type: About
  url: https://builtai.co/about.html
- group: commercial
  href: https://artifacts.apis.io/built-ai/terms/built-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/built-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/built-ai/privacy/built-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/built-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/built-ai/eligibility/built-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/built-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/built-ai/ai-preferences/built-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/built-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/built-ai/data-license/built-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/built-ai-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on any discovered host.
  evidence:
  - status: 0
    url: https://api.builtai.co/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: Built AI provides an AI-native operating system for institutional real estate, unifying data into a knowledge graph that powers deterministic, auditable workflows across asset management, acquisitions, finance, and governance. The platform offers AI agents, a knowledge engine, and secure multi‑tenant infrastructure, enabling institutions to replace spreadsheet‑and‑email stacks with real‑time, citation‑backed decision making.
image: https://builtai.co/assets/og-card.png
layout: provider
modified: '2026-10-29'
name: Built AI
nav: Providers
network: true
overview: 'Built AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Artificial Intelligence, Platform, and Institutional.


  Built AI''s developer surface includes documentation, pricing, and 13 more developer resources.'
plans:
- name: Built AI Plans Pricing
  plan_count: 0
  slug: built-ai-plans-pricing
random_paper: 31
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 15.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.72
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/built-ai/built-ai-2026-11-03T122743.png
security:
- kind: domain-security
  name: Built AI Domain Security
  slug: built-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: built-ai
tags:
- Company
- Real Estate
- Artificial Intelligence
- Platform
- Institutional
website: https://www.builtai.co/
---
