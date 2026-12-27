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
- group: company
  title: ''
  type: Newsroom
  url: https://linearsciences.com/press/
- group: other
  href: https://artifacts.apis.io/linear-health-sciences/hosts/linear-health-sciences-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/linear-health-sciences-hosts.yml
- group: other
  href: https://artifacts.apis.io/linear-health-sciences/vendors/linear-health-sciences-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/linear-health-sciences-vendors.yml
- group: auth
  href: https://artifacts.apis.io/linear-health-sciences/security/linear-health-sciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linear-health-sciences-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://linearsciences.com
coverage:
  checked: '2026-12-06'
  detail: The provider's website is a static HTML site with no publicly documented API or machine‑readable spec.
  evidence:
  - status: 200
    url: https://linearsciences.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: Linear Health Sciences develops medical devices and solutions aimed at improving vascular access and infusion therapy. Their products focus on reducing IV dislodgement and enhancing patient safety, particularly in pediatric care. The company provides detailed product information, clinical resources, and regulatory guidance through their website, but currently does not expose a public API or machine‑readable specifications.
image: https://linearsciences.com/wp-content/uploads/2020/02/Orchid-O.png
layout: provider
modified: '2026-12-05'
name: Linear Health Sciences
nav: Providers
network: true
overview: Linear Health Sciences is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Vascular Access, Infusion Therapy, and Pediatric Care.
random_paper: 0
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.32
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
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.3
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
screenshot: https://apis.io/screenshots/linear-health-sciences/linear-health-sciences-2026-12-08T224754.png
security:
- kind: domain-security
  name: Linear Health Sciences Domain Security
  slug: linear-health-sciences-domain-security
  summary_line: TLSv1.3 · DMARC
slug: linear-health-sciences
tags:
- Company
- Medical Devices
- Vascular Access
- Infusion Therapy
- Pediatric Care
website: https://linearsciences.com
---
