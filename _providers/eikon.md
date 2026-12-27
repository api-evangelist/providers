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
  type: BlogRSS
  url: https://www.eikontx.com/feed/
- group: company
  title: ''
  type: News
  url: https://www.eikontx.com/news/
- group: operate
  title: ''
  type: Contact
  url: https://www.eikontx.com/contact/
- group: company
  title: ''
  type: Website
  url: https://www.eikontx.com/
- group: company
  title: ''
  type: About
  url: https://www.eikontx.com/about-us/
- group: other
  title: ''
  type: Platform
  url: https://www.eikontx.com/platform/
- group: other
  title: ''
  type: Pipeline
  url: https://www.eikontx.com/pipeline/
- group: company
  title: ''
  type: Blog
  url: https://www.eikontx.com/news/
- group: operate
  title: ''
  type: Support
  url: https://www.eikontx.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.eikontx.com/privacy-policy/
- group: company
  title: ''
  type: Investors
  url: https://investors.eikontx.com/
- group: company
  title: ''
  type: Careers
  url: https://www.eikontx.com/join-us/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/eikon-therapeutics-inc/
- group: auth
  href: https://artifacts.apis.io/eikon/security/eikon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eikon-domain-security.yml
- group: other
  href: https://artifacts.apis.io/eikon/privacy/eikon-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eikon-privacy-policy.yml
created: '2026-07-17'
description: Eikon Therapeutics is a biopharmaceutical company that integrates Nobel Prize-winning super-resolution single-molecule tracking (SMT) microscopy, advanced engineering, automation, and high-performance computing to visualize and measure the real-time movement of individual proteins in living cells. This proprietary live-cell imaging platform screens protein-ligand interactions across millions of cells per day, generating large, high-dimensional datasets that power the discovery and development of novel small-molecule medicines. Eikon advances a clinical- and preclinical-stage oncology and immunology pipeline, including EIK1001 (a TLR7/8 agonist) and IMP1734 (a selective PARP1 inhibitor). Backed by General Catalyst, the company is headquartered in Millbrae, California with offices in New York and Jersey City.
image: https://www.eikontx.com/wp-content/uploads/2024/11/metadata_social_thumbnail2.jpg
layout: provider
modified: '2026-10-06'
name: Eikon
nav: Providers
network: true
overview: 'Eikon is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Biotechnology, Pharmaceuticals, and Drug Discovery.


  Eikon''s developer surface includes product news, engineering blog, support, and 12 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 12.1
      score: 3.7
      weight: 0.15
    base: 8.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.7
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 7.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/eikon/eikon-2026-07-25T213018.png
security:
- kind: domain-security
  name: Eikon Domain Security
  slug: eikon-domain-security
  summary_line: TLSv1.3 · DMARC
slug: eikon
tags:
- Company
- Healthcare
- Biotechnology
- Pharmaceuticals
- Drug Discovery
- Oncology
- Life Sciences
- Microscopy
- Machine Learning
website: https://www.eikontx.com/
---
