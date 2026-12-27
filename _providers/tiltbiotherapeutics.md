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
  href: https://artifacts.apis.io/tiltbiotherapeutics/hosts/tiltbiotherapeutics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tiltbiotherapeutics-hosts.yml
- group: auth
  href: https://artifacts.apis.io/tiltbiotherapeutics/security/tiltbiotherapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tiltbiotherapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tiltbio.com/
- group: company
  title: ''
  type: About
  url: https://tiltbio.com/about-tilt/
- group: other
  title: ''
  type: Leadership
  url: https://tiltbio.com/about-tilt/our-team-2/
- group: company
  title: ''
  type: Blog
  url: https://tiltbio.com/news-events/
- group: operate
  title: ''
  type: Support
  url: https://tiltbio.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tiltbio.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://fi.linkedin.com/company/tilt-biotherapeutics-ltd
coverage:
  checked: '2026-12-24'
  detail: TILT Biotherapeutics is a clinical-stage oncolytic-virus biotech whose tiltbio.com site links no developer portal, docs or API, and /openapi.json and /swagger.json on it return 404 (only the stock WordPress /wp-json/ CMS endpoint answers).
  evidence:
  - status: 200
    url: https://tiltbio.com/
  - status: 404
    url: https://tiltbio.com/openapi.json
  - status: 404
    url: https://tiltbio.com/swagger.json
  reason: not-a-software-company
  state: none
created: '2026-12-23'
description: TILT Biotherapeutics (TILT Biotherapeutics Ltd) is a clinical-stage biotechnology company based in Helsinki, Finland, developing next-generation immunotherapies for solid tumors. Its patented TILT technology uses intravenously delivered oncolytic adenoviruses armed with immunostimulatory cytokines, such as the investigational therapy TILT-123 (igrelimogene litadenorepvec), to turn immunologically cold tumors hot and enhance T-cell responses. The company publishes no public API or developer portal.
image: https://tiltbio.com/userassets/uploads/2021/05/cropped-Tilt-final-logo-Blu.png
layout: provider
modified: '2026-12-24'
name: TILT Biotherapeutics
nav: Providers
network: true
overview: 'TILT Biotherapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Immunotherapy, Oncology, and Oncolytic Viruses.


  TILT Biotherapeutics'' developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 8.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.01
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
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
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TILT Biotherapeutics Domain Security
  slug: tiltbiotherapeutics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tiltbiotherapeutics
tags:
- Company
- Biotechnology
- Immunotherapy
- Oncology
- Oncolytic Viruses
- Clinical Stage
- Finland
website: https://tiltbio.com/
---
