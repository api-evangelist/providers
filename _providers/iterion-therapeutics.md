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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/iterion-therapeutics/well-known/iterion-therapeutics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/iterion-therapeutics-well-known.yml
- group: other
  href: https://artifacts.apis.io/iterion-therapeutics/hosts/iterion-therapeutics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/iterion-therapeutics-hosts.yml
- group: auth
  href: https://artifacts.apis.io/iterion-therapeutics/security/iterion-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iterion-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://iteriontherapeutics.com/
coverage:
  checked: '2026-12-04'
  detail: No public API documentation or machine-readable contract was found after probing known spec endpoints.
  evidence:
  - status: 404
    url: https://iteriontherapeutics.com/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-12-04'
description: Iterion Therapeutics is a clinical‑stage biopharmaceutical company focused on developing novel small‑molecule therapeutics that target the Wnt/β‑catenin signaling pathway in cancer. Their lead program, tegavivint, selectively degrades nuclear β‑catenin, aiming to treat Wnt‑driven tumors such as hepatocellular carcinoma. The company advances its pipeline through pre‑clinical and early‑stage clinical studies, emphasizing innovative mechanisms to address unmet oncology needs.
image: https://iteriontherapeutics.com/wp-content/uploads/2020/08/diagnostic-lab-case-gallery-1.jpg
layout: provider
modified: '2026-12-04'
name: Iterion Therapeutics
nav: Providers
network: true
overview: Iterion Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biopharma, Oncology, Wnt signaling, and Small Molecule.
random_paper: 24
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.43
      facet: regulatory
      mean: 15.1
      score: 5.6
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.4
  coverage:
    artifact_dirs: 6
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
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/iterion-therapeutics/iterion-therapeutics-2026-12-08T221421.png
security:
- kind: domain-security
  name: Iterion Therapeutics Domain Security
  slug: iterion-therapeutics-domain-security
  summary_line: TLSv1.3
slug: iterion-therapeutics
tags:
- Company
- Biopharma
- Oncology
- Wnt signaling
- Small Molecule
website: https://iteriontherapeutics.com/
---
