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
  href: https://artifacts.apis.io/spear-bio/hosts/spear-bio-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/spear-bio-hosts.yml
- group: other
  href: https://artifacts.apis.io/spear-bio/vendors/spear-bio-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/spear-bio-vendors.yml
- group: auth
  href: https://artifacts.apis.io/spear-bio/security/spear-bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spear-bio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spear.bio/
- group: company
  title: ''
  type: Blog
  url: https://spear.bio/about-us/news/
- group: operate
  title: ''
  type: Support
  url: https://spear.bio/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://spear.bio/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://spear.bio/terms-of-use/
- group: company
  title: ''
  type: Careers
  url: https://spear.bio/about-us/careers/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/spearbio/
- group: other
  title: ''
  type: X
  url: https://twitter.com/spearbio/
created: '2026-12-22'
description: Spear Bio is a life-science tools company that developed SPEAR (Successive Proximity Extension Amplification Reaction), a patented homogeneous, wash-free immunoassay technology for ultra-sensitive protein biomarker detection from ultra-small sample volumes (1 µL or less), read out on standard qPCR instruments. It sells SPEAR UltraDetect assay kits, the SPEAR Reaction Kit, SPEAR S.W.I.F.T. and data-analysis tools, plus evaluation and research-accelerator services for neurology, immunology and infectious-disease research. No public developer API was found on its website.
image: https://spear.bio/wp-content/uploads/2024/07/favicon.png
layout: provider
modified: '2026-12-24'
name: Spear Bio
nav: Providers
network: true
overview: 'Spear Bio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Life Sciences, Biomarkers, and Immunoassays.


  Spear Bio''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 9.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.84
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
    developer_ergonomics: 7.0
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
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Spear Bio Domain Security
  slug: spear-bio-domain-security
  summary_line: TLSv1.3 · DMARC
slug: spear-bio
tags:
- Company
- Biotechnology
- Life Sciences
- Biomarkers
- Immunoassays
- Diagnostics
- Proteomics
website: https://spear.bio/
---
