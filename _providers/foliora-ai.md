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
    operation_distinctiveness: distinct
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Foliora API provides AI search integration endpoints as described in the developer documentation.
  name: Foliora API
  slug: foliora-api
- description: 'Foliora API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: Foliora API
  slug: foliora-ai-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/foliora-ai/plans/foliora-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/foliora-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/foliora-ai/rules/foliora-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/foliora-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/foliora-ai/vocabulary/foliora-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/foliora-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/foliora-ai/conformance/foliora-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/foliora-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/foliora-ai/llms/foliora-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/foliora-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/foliora-ai/well-known/foliora-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/foliora-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/foliora-ai/hosts/foliora-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/foliora-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/foliora-ai/vendors/foliora-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/foliora-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.foliora.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.foliora.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.foliora.ai/pricing
- group: auth
  href: https://artifacts.apis.io/foliora-ai/security/foliora-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/foliora-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://foliora.ai/
coverage:
  checked: '2026-11-08'
  detail: Documentation pages exist but provide no machine‑readable API contract.
  evidence:
  - status: 200
    url: https://www.foliora.ai/learn
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: Foliora provides managed AI search solutions that help businesses showcase their products to AI assistants. Their platform teaches AI what you sell, publishes evidence on your domain, and continuously improves the recommendation cycle, enabling buyers to receive tailored company suggestions from AI. The service focuses on integrating product data, generating searchable AI-friendly content, and offering tools for ongoing optimization of AI-driven discovery.
image: https://www.foliora.ai/opengraph-image
layout: provider
modified: '2026-11-08'
name: Foliora
nav: Providers
network: true
overview: 'Foliora is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Search, Marketing, Software-as-a-Service, and Technology.


  The Foliora catalog on APIs.io includes 1 Spectral governance ruleset.


  Foliora''s developer surface includes pricing and 12 more developer resources.'
plans:
- name: Foliora Plans Pricing
  plan_count: 2
  slug: foliora-ai-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: Foliora API Rules
  rule_count: 26
  severity_counts:
    error: 24
    hint: 0
    info: 1
    warn: 1
  slug: foliora-ai-rules
score:
  band: emerging
  composite: 19.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 20.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.83
  coverage:
    artifact_dirs: 14
    catalog_earned: 45.8
    catalog_earned_first_party: 8.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 19.8
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/foliora-ai/foliora-ai-2026-12-08T210331.png
security:
- kind: domain-security
  name: Foliora Domain Security
  slug: foliora-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: foliora-ai
tags:
- Artificial Intelligence
- Search
- Marketing
- Software-as-a-Service
- Technology
- Company
website: https://foliora.ai/
---
