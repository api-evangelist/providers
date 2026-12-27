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
  href: https://artifacts.apis.io/fabricnano/hosts/fabricnano-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fabricnano-hosts.yml
- group: other
  href: https://artifacts.apis.io/fabricnano/vendors/fabricnano-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fabricnano-vendors.yml
- group: auth
  href: https://artifacts.apis.io/fabricnano/security/fabricnano-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fabricnano-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fabricnano.com/
- group: operate
  title: ''
  type: Support
  url: https://www.fabricnano.com/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fabricnano.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fabricnano.com/terms/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fabricnano
created: '2026-12-16'
description: FabricNano is a London-based biotechnology company (backed by Atomico) enabling a cell-free future with enzyme immobilization. It engineers enzymes to immobilize on environmentally friendly, scalable supports, using high-throughput materials screening and its FabricNano Immobilization Engineering process to turn biocatalysis projects into commercially viable, drop-in biocatalyst products for industry. No public developer API is published on its website.
image: https://fabricnano.com/wp-content/uploads/2023/11/Rectangle-1910-1024x641.png
layout: provider
modified: '2026-12-16'
name: FabricNano
nav: Providers
network: true
overview: 'FabricNano is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Enzymes, Biocatalysis, and Enzyme Immobilization.


  FabricNano''s developer surface includes support and 7 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 15.1
      score: 8.8
      weight: 0.15
    base: 9.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.22
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FabricNano Domain Security
  slug: fabricnano-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fabricnano
tags:
- Company
- Biotechnology
- Enzymes
- Biocatalysis
- Enzyme Immobilization
- Synthetic Biology
- Sustainability
website: https://www.fabricnano.com/
---
