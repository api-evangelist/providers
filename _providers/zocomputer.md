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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.zo.computer
  baseurl_source: spec
  conformant_ops: 2
  description: The AI API from Zocomputer — 3 operation(s) for ai.
  name: Zocomputer AI API
  slug: zocomputer-ai-api
- baseURL: https://api.zo.computer
  baseurl_source: spec
  description: The Personas API from Zocomputer — 1 operation(s) for personas.
  name: Zocomputer Personas API
  slug: zocomputer-personas-api
artifact_total: 7
collections:
- collection_type: open
  name: Zo AI API
  slug: open-zocomputer-ai-api
- collection_type: open
  name: Zo AI Personas API
  slug: open-zocomputer-personas-api
common:
- group: auth
  href: https://artifacts.apis.io/zocomputer/security/zocomputer-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zocomputer-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zocomputer/security/zocomputer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zocomputer-domain-security.yml
created: '2026-07-17'
description: Zocomputer is a company surfaced as a portfolio company of lightspeed-venture-partners and added to the API Evangelist network as a stub for enrichment. This profile is a lead awaiting the enrichment pipeline.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zocomputer.png
layout: provider
modified: '2026-07-17'
name: Zocomputer
nav: Providers
network: true
overview: 'Zocomputer publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: AI API and Personas API. Tagged areas include Company.


  The Zocomputer catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Zocomputer API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: zocomputer-rules
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 20.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.96
  coverage:
    artifact_dirs: 21
    catalog_earned: 26.5
    catalog_earned_first_party: 0.0
    catalog_gap: 88.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 13.6
    contract_quality: 53.7
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
  previous_composite: 20.0
  provenance:
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Zocomputer Domain Security
  slug: zocomputer-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Zocomputer Vulnerability Disclosure
  slug: zocomputer-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: zocomputer
tags:
- Company
---
