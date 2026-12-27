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
  href: https://artifacts.apis.io/leah-labs/hosts/leah-labs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/leah-labs-hosts.yml
- group: other
  href: https://artifacts.apis.io/leah-labs/vendors/leah-labs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/leah-labs-vendors.yml
- group: auth
  href: https://artifacts.apis.io/leah-labs/security/leah-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leah-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.leahlabs.com
coverage:
  checked: '2026-12-20'
  detail: The company provides no public developer program or API documentation.
  evidence:
  - status: 200
    url: https://leahlabs.com
  reason: no-developer-program
  state: none
created: '2026-12-20'
description: LEAH Labs is a biotech company focused on designing cell therapies for pets, leveraging CAR‑T technology to treat cancer in dogs. Their platform engineers living immune cells to fight canine cancers, aiming to translate discoveries to human oncology. Founded by a PhD researcher, the company combines gene‑editing expertise with veterinary clinical trials, offering treatments at no cost to participating families. LEAH Labs positions itself as the world’s only commercial CAR‑T cell therapy provider for dogs, advancing both animal and human health.
layout: provider
modified: '2026-12-20'
name: LEAH Labs
nav: Providers
network: true
overview: LEAH Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Cell Therapy, Veterinary Medicine, CAR-T, and Oncology.
random_paper: 33
score:
  band: minimal
  composite: 2.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.53
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: LEAH Labs Domain Security
  slug: leah-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: leah-labs
tags:
- Biotechnology
- Cell Therapy
- Veterinary Medicine
- CAR-T
- Oncology
website: http://www.leahlabs.com
---
