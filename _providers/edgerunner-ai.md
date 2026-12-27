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
api_count: 1
apis:
- description: EdgeRunner AI provides generative AI models for edge devices, targeting defense, intelligence, and enterprise use cases.
  name: EdgeRunner AI API
  slug: edgerunner-ai-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/edgerunner-ai/hosts/edgerunner-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/edgerunner-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/edgerunner-ai/vendors/edgerunner-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/edgerunner-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.edgerunnerai.com/policies/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.edgerunnerai.com/policies/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.edgerunnerai.com/news
- group: auth
  href: https://artifacts.apis.io/edgerunner-ai/security/edgerunner-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/edgerunner-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.edgerunnerai.com/
created: '2026-11-30'
description: EdgeRunner AI builds generative AI models that run on edge devices for defense, intelligence, and enterprise use cases. Their platform enables on‑device, air‑gapped AI execution, protecting sensitive data while delivering low‑latency, domain‑specific assistance for military, manufacturing, transportation, oil & gas, health care, and financial services. The company emphasizes data security, mission adaptability, and hardware‑agnostic deployment, offering a public benchmark leaderboard and customizable small language models for secure, local AI workloads.
image: https://www.edgerunnerai.com/edgerunnerai-preview.png
layout: provider
modified: '2026-11-30'
name: EdgeRunner AI
nav: Providers
network: true
overview: EdgeRunner AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Edge Computing, Defense, Enterprise, and Generative AI.
random_paper: 38
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 17.9
      score: 10.0
      weight: 0.15
    base: 9.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.11
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/edgerunner-ai/edgerunner-ai-2026-12-08T203245.png
security:
- kind: domain-security
  name: EdgeRunner AI Domain Security
  slug: edgerunner-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: edgerunner-ai
tags:
- Artificial Intelligence
- Edge Computing
- Defense
- Enterprise
- Generative AI
website: https://www.edgerunnerai.com/
---
