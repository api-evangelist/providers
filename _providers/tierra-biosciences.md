---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://tierrabiosciences.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.revr.bio/ — a different registrable domain (tierrabiosciences.com -> revr.bio), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  href: https://artifacts.apis.io/tierra-biosciences/security/tierra-biosciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tierra-biosciences-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tierrabiosciences.com
- group: start
  title: ''
  type: Login
  url: https://proteinplatform.tierrabiosciences.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://proteinplatform.tierrabiosciences.com/terms-of-service
created: '2026-07-17'
description: Tierra Biosciences is a San Leandro, California synthetic biology company using AI-guided, cell-free protein production to synthesize custom proteins on demand for pharmaceutical, industrial, and agricultural research. Its customer-facing Tierra Protein Platform is a web-based eCommerce ordering portal where researchers enter protein sequences and get custom proteins synthesized, validated, and shipped. The company (rebranding toward Revr Bio) is backed by prosus-ventures and Material Impact. No public developer API, SDK, or programmatic-access surface is currently published; this profile was enriched and confirmed as a web-platform-only provider.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tierra-biosciences.png
layout: provider
modified: '2026-07-21'
name: Tierra Biosciences
nav: Providers
network: true
overview: Tierra Biosciences is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Frontier Tech, Synthetic Biology, Protein Synthesis, and Biotechnology.
random_paper: 11
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.35
      facet: regulatory
      mean: 12.1
      score: 3.1
      weight: 0.15
    base: 7.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.45
  coverage:
    artifact_dirs: 3
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tierra-biosciences/tierra-biosciences-2026-09-02T163728.png
security:
- kind: domain-security
  name: Tierra Biosciences Domain Security
  slug: tierra-biosciences-domain-security
  summary_line: TLSv1.3 · HSTS
slug: tierra-biosciences
tags:
- Company
- Frontier Tech
- Synthetic Biology
- Protein Synthesis
- Biotechnology
- Life Sciences
- Artificial Intelligence
website: https://tierrabiosciences.com
---
