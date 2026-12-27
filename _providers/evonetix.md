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
  href: https://artifacts.apis.io/evonetix/security/evonetix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evonetix-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.evonetix.com
created: '2026-07-17'
description: Evonetix is a Cambridge, UK deep-technology company developing a benchtop DNA synthesis platform built on semiconductor technology. Its core innovation is a silicon chip carrying thousands of independently thermally-controlled reaction sites, allowing many DNA strands to be synthesised in parallel with per-site temperature control, in-process error detection and correction, and assembly of high-fidelity genes at the desktop. The company's goal is to give synthetic biology, life-science, and drug-discovery researchers accurate, on-demand access to synthetic DNA without relying on centralised outsourced gene foundries. Evonetix was surfaced as a portfolio company of the deep-tech venture firm DCVC and added to the API Evangelist network. As of this enrichment pass the company publishes no public API, developer portal, or SDK, and its primary web domain (evonetix.com) resolves to a suspended-account placeholder page.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/evonetix.png
layout: provider
modified: '2026-07-19'
name: Evonetix
nav: Providers
network: true
overview: Evonetix is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Synthetic Biology, DNA Synthesis, Semiconductors, and Biotechnology.
random_paper: 2
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 12.1
      score: 1.1
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.17
  coverage:
    artifact_dirs: 3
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
  previous_composite: 3.2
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
screenshot: https://apis.io/screenshots/evonetix/evonetix-2026-07-25T213812.png
security:
- kind: domain-security
  name: Evonetix Domain Security
  slug: evonetix-domain-security
  summary_line: DMARC
slug: evonetix
tags:
- Company
- Synthetic Biology
- DNA Synthesis
- Semiconductors
- Biotechnology
- Gene Synthesis
- Life Sciences
- Deep Tech
website: https://www.evonetix.com
---
