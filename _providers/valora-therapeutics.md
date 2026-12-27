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
  href: https://artifacts.apis.io/valora-therapeutics/hosts/valora-therapeutics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/valora-therapeutics-hosts.yml
- group: other
  href: https://artifacts.apis.io/valora-therapeutics/vendors/valora-therapeutics-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/valora-therapeutics-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://valoratherapeutics.com/Terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://valoratherapeutics.com/Privacy
- group: auth
  href: https://artifacts.apis.io/valora-therapeutics/security/valora-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/valora-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://valoratherapeutics.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/valora-therapeutics-inc/
created: '2026-12-24'
description: Valora Therapeutics is a privately held biotechnology company headquartered in San Diego, California, that began R&D operations in mid-2024. It develops AbLec multispecific antibodies (antibody-lectin chimeras, a platform invented by Dr. Jessica Stark in Dr. Carolyn Bertozzi's lab at Stanford University) and T-Lec T cell engagers, antibody-engineering platforms that decoy the glyco-immune checkpoint to overcome glycan-mediated immune suppression in cancer and autoimmune disease. The company does not publish a public developer API.
image: https://valoratherapeutics.com/media/og-image.png
layout: provider
modified: '2026-12-24'
name: Valora Therapeutics
nav: Providers
network: true
overview: Valora Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Antibodies, Immunotherapy, and Oncology.
random_paper: 27
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.4
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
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
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Valora Therapeutics Domain Security
  slug: valora-therapeutics-domain-security
  summary_line: TLSv1.3 · HSTS
slug: valora-therapeutics
tags:
- Company
- Biotechnology
- Antibodies
- Immunotherapy
- Oncology
- Autoimmune Disease
- Drug Discovery
website: https://valoratherapeutics.com/
---
