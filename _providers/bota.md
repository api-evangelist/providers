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
- group: other
  href: https://artifacts.apis.io/bota/hosts/bota-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bota-hosts.yml
- group: auth
  href: https://artifacts.apis.io/bota/security/bota-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bota-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bota.bio/
coverage:
  checked: '2026-10-03'
  detail: The provider's documentation site bota.bio returns only JavaScript-rendered pages with no machine-readable API spec.
  evidence:
  - status: 200
    url: https://bota.bio/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-03'
description: Bota provides biotechnology‑derived ingredients for the food, nutrition, and personal‑care markets. It produces bio‑preservatives, nutritional supplements, clean‑label food ingredients, and synthetic biological materials for personal‑care formulations. The company also offers custom protein, enzyme, and peptide services, including rapid iterative enzyme engineering and high‑performance protein solutions, supported by its biofoundry and pilot‑scale manufacturing facilities.
layout: provider
modified: '2026-10-03'
name: Bota
nav: Providers
network: true
overview: Bota is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biosynthesis, Enzyme Engineering, Protein Engineering, Food Nutrition, and Personal Care.
random_paper: 22
score:
  band: minimal
  composite: 2.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.36
  coverage:
    artifact_dirs: 7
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
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 2.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bota/bota-2026-11-03T122337.png
security:
- kind: domain-security
  name: Bota Domain Security
  slug: bota-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bota
tags:
- Biosynthesis
- Enzyme Engineering
- Protein Engineering
- Food Nutrition
- Personal Care
- Biomanufacturing
website: https://bota.bio/
---
