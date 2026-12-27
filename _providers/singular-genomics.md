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
  href: https://artifacts.apis.io/singular-genomics/hosts/singular-genomics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/singular-genomics-hosts.yml
- group: other
  href: https://artifacts.apis.io/singular-genomics/vendors/singular-genomics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/singular-genomics-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.singulargenomics.com/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/scverse
- group: auth
  href: https://artifacts.apis.io/singular-genomics/security/singular-genomics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/singular-genomics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.singulargenomics.com/
- group: docs
  title: ''
  type: Documentation
  url: https://support.singulargenomics.com
- group: operate
  title: ''
  type: Support
  url: https://support.singulargenomics.com
- group: start
  title: ''
  type: GettingStarted
  url: https://www.singulargenomics.com/g4x
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.singulargenomics.com/legal/terms-and-conditions-of-sale
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.singulargenomics.com/legal/privacy
- group: other
  href: https://artifacts.apis.io/singular-genomics/privacy/singular-genomics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/singular-genomics-privacy-policy.yml
created: '2026-10-25'
description: Singular Genomics develops the G4X spatial genomics platform, delivering high‑throughput in‑situ multi‑omics at subcellular resolution for precision diagnostics and research. Their technology integrates RNA, protein and morphology profiling on a single FFPE tissue section, enabling comprehensive spatial transcriptomics and proteomics for advanced pathology and biomedical studies.
layout: provider
modified: '2026-10-25'
name: Singular Genomics
nav: Providers
network: true
overview: 'Singular Genomics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Genomics, Spatial, Multiomics, and Bioinformatics.


  Singular Genomics'' developer surface includes documentation, support, getting-started guide, and 9 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.18
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 46.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/singular-genomics/singular-genomics-2026-11-03T143236.png
security:
- kind: domain-security
  name: Singular Genomics Domain Security
  slug: singular-genomics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: singular-genomics
tags:
- Company
- Genomics
- Spatial
- Multiomics
- Bioinformatics
website: https://www.singulargenomics.com/
---
