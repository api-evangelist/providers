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
  href: https://artifacts.apis.io/hemotune/hosts/hemotune-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hemotune-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.hemotune.com/about-us/newsroom/
- group: other
  title: ''
  type: Leadership
  url: https://www.hemotune.com/about-us/team/
- group: auth
  href: https://artifacts.apis.io/hemotune/security/hemotune-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hemotune-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hemotune.com/
coverage:
  checked: '2026-12-03'
  detail: Hemotune website is a JavaScript‑rendered site with no machine‑readable API specification discovered.
  evidence:
  - status: 200
    url: https://www.hemotune.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-03'
description: Hemotune is a health‑technology company that develops personalized medication‑tuning platforms leveraging AI and pharmacogenomics to optimize drug dosing for individual patients. The firm offers a suite of APIs enabling integration of its dosing algorithms, patient data management, and analytics into electronic health record systems and clinical decision support tools. Hemotune aims to improve therapeutic outcomes, reduce adverse drug reactions, and support clinicians in precision medicine initiatives across hospitals and research institutions.
image: https://www.hemotune.com/wp-content/uploads/bead-frontpage-851x870.png
layout: provider
modified: '2026-12-03'
name: Hemotune
nav: Providers
network: true
overview: Hemotune is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include magnetic separation, Nanoparticles, blood purification, Gene Therapy, and sepsis therapy.
random_paper: 29
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 5.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.5
  coverage:
    artifact_dirs: 8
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
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hemotune/hemotune-2026-12-08T214351.png
security:
- kind: domain-security
  name: Hemotune Domain Security
  slug: hemotune-domain-security
  summary_line: TLSv1.3
slug: hemotune
tags:
- magnetic separation
- Nanoparticles
- blood purification
- Gene Therapy
- sepsis therapy
- bioseparation
- Healthcare
website: https://www.hemotune.com/
---
