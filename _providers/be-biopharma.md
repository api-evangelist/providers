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
  href: https://artifacts.apis.io/be-biopharma/security/be-biopharma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/be-biopharma-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/be-biopharma/llms/be-biopharma-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/be-biopharma-llms.txt
- group: company
  title: ''
  type: Website
  url: https://be.bio/
- group: other
  title: ''
  type: Archive
  url: https://web.archive.org/web/20260513184102/https://be.bio/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/be-biopharma-inc
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/be-biopharma_stock/
coverage:
  checked: '2026-08-06'
  detail: Be Biopharma's own domain be.bio no longer resolves — its authoritative nameservers (ns1.g02.cfdns.net) return SOA only for both the apex and www, so there is no host left to probe; the site was last archived 2026-05-13, the company terminated its lead BeCoMe-9 hemophilia B trial in June 2026, and LinkedIn now lists a single employee.
  evidence:
  - status: 0
    url: https://be.bio/
  - status: 404
    url: https://www.be.bio/.well-known/security.txt
  - status: 404
    url: https://www.be.bio/.well-known/openid-configuration
  - status: 404
    url: https://www.be.bio/.well-known/ai-plugin.json
  - status: 200
    url: https://web.archive.org/web/20260513184102/https://be.bio/
  - status: 200
    url: https://api.github.com/search/users?q=bebiopharma+OR+be-biopharma
  reason: defunct
  state: none
created: '2026-08-06'
description: 'Be Biopharma (Be Bio) is a Cambridge, Massachusetts clinical-stage biotechnology company founded in October 2020 by Longwood Fund together with B cell engineering researchers David Rawlings, M.D. and Richard James, Ph.D. of Seattle Children''s Research Institute. The company develops engineered B Cell Medicines (BCMs) — a patient''s own B cells engineered to produce a therapeutic protein — for genetic disease, cancer and other serious conditions. Its lead candidate, BE-101, inserted a functional Factor IX gene into primary human B cells for hemophilia B and held FDA Orphan Drug and Fast Track designations; a second program, BE-102, targeted hypophosphatasia. The company raised $82M in October 2024 and $92M in a January 2025 Series C, dosed the first participant in the Phase 1/2 BeCoMe-9 trial in July 2025, and terminated that trial in June 2026 for stated strategic business reasons. Be Biopharma is a therapeutics developer, not a software company: it has never published a developer
  program, API, SDK or machine-readable contract.'
layout: provider
modified: '2026-08-06'
name: Be Biopharma
nav: Providers
network: true
overview: Be Biopharma is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Life Sciences, Cell Therapy, and Gene Therapy.
random_paper: 31
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 12.1
      score: 1.1
      weight: 0.15
    base: 5.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.53
  coverage:
    artifact_dirs: 4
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
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 3.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Be Biopharma Domain Security
  slug: be-biopharma-domain-security
  summary_line: no transport/DNS hardening detected
slug: be-biopharma
tags:
- Company
- Biotechnology
- Life Sciences
- Cell Therapy
- Gene Therapy
- Pharmaceuticals
- Healthcare
- Clinical Trials
- Rare Disease
website: https://be.bio/
---
