---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  href: https://artifacts.apis.io/celestial-ai/security/celestial-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/celestial-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.celestial.ai/
- group: company
  title: ''
  type: Press
  url: https://www.marvell.com/company/newsroom/marvell-completes-acquisition-of-celestial-ai.html
coverage:
  checked: '2026-08-09'
  detail: Marvell closed its acquisition of Celestial AI on 2 February 2026 and celestial.ai now returns a 301 to marvell.com/ai.html for every path, so the photonics company's own site — which in its final November 2025 archived state had only Home, About, Solutions, Team, Careers and Contact and no developer, docs, SDK or GitHub link at all — no longer exists to profile.
  evidence:
  - status: 301
    url: https://www.celestial.ai/
  - status: 403
    url: https://www.celestial.ai/.well-known/agent-card.json
  - status: 200
    url: https://www.marvell.com/company/newsroom/marvell-completes-acquisition-of-celestial-ai.html
  reason: defunct
  state: none
created: '2026-08-09'
description: Celestial AI was a Santa Clara, California silicon-photonics company and the creator of the Photonic Fabric optical interconnect technology platform, which replaces electrical links between compute and memory with light in order to scale AI accelerators within a package, package-to-package, and across racks. The company raised more than $515 million across Series B and Series C rounds and introduced the Photonic Fabric Module, an SoC carrying optical interconnect in the middle of the silicon die. Marvell Technology completed its acquisition of Celestial AI on 2 February 2026 in a cash-and-stock deal reported at approximately $3.25 billion; the technology and team were folded into Marvell's Data Center Group and Celestial AI no longer operates as an independent entity. Its product was semiconductor hardware and IP sold to hyperscalers and accelerator vendors, not software, and it never published a developer program, public API, SDK, or machine-readable API contract.
layout: provider
modified: '2026-08-09'
name: Celestial AI
nav: Providers
network: true
overview: Celestial AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, Silicon Photonics, Optical Interconnect, and AI Infrastructure.
random_paper: 37
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 4.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.71
  coverage:
    artifact_dirs: 3
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  previous_composite: 2.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/celestial-ai/celestial-ai-2026-09-02T145025.png
security:
- kind: domain-security
  name: Celestial AI Domain Security
  slug: celestial-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: celestial-ai
tags:
- Company
- Semiconductors
- Silicon Photonics
- Optical Interconnect
- AI Infrastructure
- Data Center
- Hardware
- Chiplets
- Acquired
website: https://www.celestial.ai/
---
