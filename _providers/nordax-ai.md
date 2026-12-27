---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Nordax AI Agentic Access
  operation_count: 14
  slug: nordax-ai-agentic-access
  summary_line: 14 operations · 2 acting
api_count: 2
apis:
- baseURL: https://api.nordax.ai
  baseurl_source: declared
  description: The Categories API from Nordax AI, for categories.
  name: Nordax AI Categories API
  slug: nordax-ai-categories-api
- baseURL: https://api.nordax.ai
  baseurl_source: declared
  description: The Entities API from Nordax AI, for entities.
  name: Nordax AI Entities API
  slug: nordax-ai-entities-api
- baseURL: https://api.nordax.ai
  baseurl_source: declared
  description: The Netp API from Nordax AI, for netp.
  name: Nordax AI Netp API
  slug: nordax-ai-netp-api
- baseURL: https://api.nordax.ai
  baseurl_source: declared
  description: The Stats API from Nordax AI, for stats.
  name: Nordax AI Stats API
  slug: nordax-ai-stats-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/nordax-ai/capabilities/nordax-ai-capability-edges.yml
  title: Nordax AI Business Capability Map
  type: CapabilityMap
  url: capabilities/nordax-ai-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/nordax-ai/security/nordax-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nordax-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nordax-ai/security/nordax-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nordax-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nordax.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.nordax.ai/developers
- group: docs
  title: ''
  type: APIReference
  url: https://www.nordax.ai/developers/api
- group: auth
  title: ''
  type: Authentication
  url: https://www.nordax.ai/developers/authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://www.nordax.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.nordax.ai/blog
created: '2026-11-19'
description: Nordax AI provides a Machine-Readable Entity Trust Infrastructure, enabling businesses to create cryptographic identities, structured profiles, and signed attestations that AI agents can verify before routing customers. The platform offers open standards, schema.org and W3C DIDs integration, pricing tiers for verified profiles, and a public entity network for AI‑driven commerce.
json_schemas:
- name: Attestation
  property_count: 5
  slug: nordax-ai-attestation
- name: EntityProfile
  property_count: 15
  slug: nordax-ai-entity-profile
- name: EntitySummary
  property_count: 11
  slug: nordax-ai-entity-summary
- name: VerifiableCredential
  property_count: 7
  slug: nordax-ai-verifiable-credential
jsonld:
- class_count: 4
  name: Nordax Ai Context
  property_count: 26
  slug: nordax-ai-context
layout: provider
modified: '2026-11-19'
name: Nordax AI
nav: Providers
network: true
overview: 'Nordax AI publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Categories API, Entities API, Netp API, and 1 more. Tagged areas include Company, Artificial Intelligence, Identity, Trust, and Platform.


  The Nordax AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nordax AI''s developer surface includes documentation, API reference, authentication, pricing, engineering blog, and 4 more developer resources.'
random_paper: 19
rate_limits:
- limit_count: 3
  name: Nordax AI Rate Limits
  slug: nordax-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Nordax AI API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: nordax-ai-rules
score:
  band: thin
  composite: 34.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.81
  coverage:
    artifact_dirs: 27
    catalog_earned: 54.5
    catalog_earned_first_party: 12.0
    catalog_gap: 60.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 57.3
    developer_ergonomics: 30.2
    discoverability: 71.4
    operational_transparency: 38.1
  previous_composite: 34.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Nordax AI Authentication
  slug: nordax-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Nordax AI Domain Security
  slug: nordax-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Nordax AI Vulnerability Disclosure
  slug: nordax-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: nordax-ai-fetch-entity-details
  slug: nordax-ai-fetch-entity-details
  url: https://artifacts.apis.io/nordax-ai/skills/nordax-ai-fetch-entity-details.md
slug: nordax-ai
tags:
- Company
- Artificial Intelligence
- Identity
- Trust
- Platform
website: https://www.nordax.ai/
---
