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
  href: https://artifacts.apis.io/third-arc-bio/security/third-arc-bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/third-arc-bio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thirdarcbio.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thirdarcbio.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thirdarcbio.com/terms-of-service/
- group: company
  title: ''
  type: Blog
  url: https://thirdarcbio.com/news/
- group: operate
  title: ''
  type: Support
  url: mailto:info@thirdarcbio.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/third-arc-bio/
- group: agent
  href: https://artifacts.apis.io/third-arc-bio/llms/third-arc-bio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/third-arc-bio-llms.txt
- group: other
  href: https://artifacts.apis.io/third-arc-bio/privacy/third-arc-bio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/third-arc-bio-privacy-policy.yml
coverage:
  checked: '2026-08-30'
  detail: Third Arc Bio is a clinical-stage antibody therapeutics developer; thirdarcbio.com is a Gatsby static marketing site with only science, pipeline, team, news and policy pages, and every contract-discovery path (/openapi.json, /swagger.json, /api-docs, /docs, /developers, /api, /graphql, /llms.txt) plus every /.well-known/ document returns the site's 404 body, while api., developer., docs. and mcp. subdomains do not resolve in DNS.
  evidence:
  - status: 200
    url: https://thirdarcbio.com/
  - status: 404
    url: https://thirdarcbio.com/openapi.json
  - status: 404
    url: https://thirdarcbio.com/developers
  - status: 404
    url: https://thirdarcbio.com/.well-known/agent-card.json
  - status: 404
    url: https://thirdarcbio.com/.well-known/api-catalog
  reason: not-a-software-company
  state: none
created: '2026-08-30'
description: Third Arc Bio is a clinical-stage biotechnology company headquartered in Lower Gwynedd, Pennsylvania, developing multifunctional antibodies that build immune synapses to precisely activate or inhibit T cells. Its ARCStim platform targets solid tumors and its ARCTag platform pursues tissue-specific precision immune regulation for immunology and inflammation (I&I) indications; lead program ARC101 is a bispecific T-cell engager in a Phase 1 trial in patients with CLDN6-expressing solid tumors. The company launched in 2022 with seed financing from Omega Funds, raised an oversubscribed $165M Series A, and closed a $52M Series A extension in February 2026 with Andreessen Horowitz joining the syndicate. Third Arc Bio publishes no public API, developer portal, SDK or machine-readable specification — it is a therapeutics developer, not a software vendor.
image: https://thirdarcbio.com/thirdarc-og-image.png
layout: provider
modified: '2026-08-30'
name: Third Arc Bio
nav: Providers
network: true
overview: 'Third Arc Bio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Therapeutics, Antibodies, and Oncology.


  Third Arc Bio''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 11.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.56
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/third-arc-bio/third-arc-bio-2026-09-02T163537.png
security:
- kind: domain-security
  name: Third Arc Bio Domain Security
  slug: third-arc-bio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: third-arc-bio
tags:
- Company
- Biotechnology
- Therapeutics
- Antibodies
- Oncology
- Immunology
- Life Sciences
- Clinical Stage
website: https://thirdarcbio.com/
---
