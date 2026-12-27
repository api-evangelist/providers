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
  href: https://artifacts.apis.io/procuri/security/procuri-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/procuri-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.procuri.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.procuri.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.procuri.ai/contact
- group: other
  href: https://artifacts.apis.io/procuri/privacy/procuri-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/procuri-privacy-policy.yml
created: '2026-07-17'
description: Procuri (procuri.ai) presents itself as an AI-powered procurement automation platform that uses specialized AI agents to discover and vet suppliers, optimize contract negotiation and pricing, monitor policy and regulatory compliance, and assess supplier and market risk for enterprise procurement teams. It was surfaced as a portfolio-lead stub of insight-partners and added to the API Evangelist network for enrichment; as of this pass the public site publishes no developer/API surface (no docs, developer, API-reference, or OpenAPI pages resolve).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/procuri.png
layout: provider
modified: '2026-07-20'
name: Procuri
nav: Providers
network: true
overview: 'Procuri is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Procurement, Sourcing, Supply Chain, and Spend Management.


  Procuri''s developer surface includes support and 4 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 8.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.94
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/procuri/procuri-2026-09-02T152111.png
security:
- kind: domain-security
  name: Procuri Domain Security
  slug: procuri-domain-security
  summary_line: TLSv1.3 · HSTS
slug: procuri
tags:
- Company
- Procurement
- Sourcing
- Supply Chain
- Spend Management
- Contract Management
- AI Agents
- Automation
- Enterprise Software
website: https://www.procuri.ai/
---
