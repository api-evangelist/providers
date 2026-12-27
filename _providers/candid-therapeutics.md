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
  href: https://artifacts.apis.io/candid-therapeutics/security/candid-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/candid-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.candidrx.com/
- group: company
  title: ''
  type: About
  url: https://www.candidrx.com/about/overview/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.candidrx.com/terms-of-use/
- group: other
  title: ''
  type: Accessibility
  url: https://www.candidrx.com/accessibility-statement/
- group: other
  title: ''
  type: BoardOfDirectors
  url: https://www.candidrx.com/about/board-of-directors/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/candid-therapeutics_stock/
- group: other
  title: ''
  type: ParentCompany
  url: https://www.ucb.com/
- group: agent
  href: https://artifacts.apis.io/candid-therapeutics/llms/candid-therapeutics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/candid-therapeutics-llms.txt
created: '2026-08-02'
description: Candid Therapeutics is a San Diego, California clinical-stage biotechnology company developing T-cell engager (TCE) antibody therapies for autoimmune and inflammatory diseases. Launched publicly in September 2024 with a $370 million Series A financing and assembled by acquiring Vignette Bio and TRC 2004, Candid in-licenses differentiated bispecific TCE assets and advances them through US clinical development. Its approach redirects T-cells to selectively deplete autoreactive B-cells, aiming for deeper and more durable depletion than conventional antibody therapy without the manufacturing burden of cell therapy. Its lead investigational asset, cizutamig, is a BCMA x CD3 bispecific antibody. UCB completed its acquisition of Candid Therapeutics on 17 June 2026 for up to $2.2 billion ($2.0 billion upfront plus up to $200 million in milestones), and the company now operates as part of UCB. Candid Therapeutics publishes no public API, developer portal, SDK, or machine-readable specification.
image: https://www.candidrx.com/wp-content/uploads/2024/08/candid-logo.png
layout: provider
modified: '2026-08-02'
name: Candid Therapeutics
nav: Providers
network: true
overview: Candid Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Life Sciences, and Immunology.
random_paper: 33
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 12.1
      score: 5.2
      weight: 0.15
    base: 7.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.21
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 6.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/candid-therapeutics/candid-therapeutics-2026-08-07T162927.png
security:
- kind: domain-security
  name: Candid Therapeutics Domain Security
  slug: candid-therapeutics-domain-security
  summary_line: DMARC
slug: candid-therapeutics
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Life Sciences
- Immunology
- Autoimmune Disease
- Clinical Trials
- Therapeutics
- Antibodies
- Drug Development
website: https://www.candidrx.com/
---
