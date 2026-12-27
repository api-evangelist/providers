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
- group: auth
  href: https://artifacts.apis.io/dot-product/security/dot-product-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dot-product-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dotproduct.xyz/
created: '2026-07-17'
description: 'Dot Product is a San Francisco AI startup founded in 2024 by Usman Masood (former CTO of Pipe and engineering manager at Stripe) and Maksim Stepanenko (previously at Coinbase, Primer, Locu, and the MIT Media Lab). The company builds "Operator," a platform of voice-first AI coworkers (agents) for operations and customer-support teams: AI agents that follow company-specific playbooks, provide 24/7 phone/voice support, and scale to fluctuating demand as an alternative to traditional call centers. Dot Product raised a $6M seed round led by Index Ventures with participation from Lachy Groom. As of this enrichment pass the company operates in stealth: the product surface (operator.xyz) does not resolve publicly and dotproduct.xyz is parked, so no public API, developer docs, SDKs, or machine-readable specifications could be verified. Sector: ai-ml.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dot-product.png
layout: provider
modified: '2026-07-18'
name: Dot Product
nav: Providers
network: true
overview: Dot Product is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Voice Agents, Customer Service, and AI Agents.
random_paper: 21
score:
  band: minimal
  composite: 2.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.49
      facet: regulatory
      mean: 17.9
      score: 1.3
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.33
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 2.3
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 1.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dot-product/dot-product-2026-07-25T212315.png
security:
- kind: domain-security
  name: Dot Product Domain Security
  slug: dot-product-domain-security
  summary_line: DNSSEC
slug: dot-product
tags:
- Company
- Artificial Intelligence
- Voice Agents
- Customer Service
- AI Agents
- Conversational AI
website: https://dotproduct.xyz/
---
