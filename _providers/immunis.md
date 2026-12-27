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
  href: https://artifacts.apis.io/immunis/security/immunis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/immunis-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/immunis/llms/immunis-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/immunis-llms.txt
- group: company
  title: ''
  type: Website
  url: https://immunisbiomedical.com/
- group: operate
  title: ''
  type: PressReleases
  url: https://immunisbiomedical.com/press-releases/
- group: operate
  title: ''
  type: Contact
  url: https://immunisbiomedical.com/contact/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/immunisbiomedical/
coverage:
  checked: '2026-08-23'
  detail: Immunis, Inc. is a clinical-stage biotech developing secretome therapeutics; its full page inventory (46 pages, read from the site's own sitemap) contains no developer, API or documentation page, and every /openapi.json, /api-docs, /graphql, /llms.txt and /.well-known/* probe on immunisbiomedical.com returned the WordPress 404 page — the only machine-readable endpoint on the host is the site's default WordPress CMS REST API at /wp-json/.
  evidence:
  - status: 404
    url: https://immunisbiomedical.com/openapi.json
  - status: 404
    url: https://immunisbiomedical.com/.well-known/api-catalog
  - status: 404
    url: https://immunisbiomedical.com/llms.txt
  - status: 404
    url: https://immunisbiomedical.com/developers
  - status: 200
    url: https://immunisbiomedical.com/wp-json/
  reason: not-a-software-company
  state: none
created: '2026-08-23'
description: 'Immunis, Inc. is a private, clinical-stage biotechnology company headquartered in Irvine, California, developing immunomodulatory secretome biologics — the mixture of proteins and factors secreted by stem cells, rather than the cells themselves — as a treatment for age- and disease-related immune decline. Its lead candidate, IMM01-STEM, is under study in the STEM-MYO Phase 1/2a trial for muscle atrophy and sarcopenia, alongside a STEM-META Phase 2 program and a STEM-K9 veterinary program. Immunis is a therapeutics developer, not a software company: it publishes no developer portal, API, SDK, webhook surface, or machine-readable API contract of any kind. Its entire public surface is a WordPress marketing and clinical-trial-recruitment site whose only machine-readable endpoint is the default WordPress REST API at /wp-json/, which serves the CMS of that site and is not an Immunis API product.'
image: https://immunisbiomedical.com/wp-content/uploads/2026/06/ImmunisLogo.png
layout: provider
modified: '2026-08-23'
name: Immunis
nav: Providers
network: true
overview: Immunis is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Life Sciences, Therapeutics, and Clinical Trials.
random_paper: 10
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
    artifact_dirs: 7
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
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.3
  provenance: null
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
screenshot: https://apis.io/screenshots/immunis/immunis-2026-09-02T145839.png
security:
- kind: domain-security
  name: Immunis Domain Security
  slug: immunis-domain-security
  summary_line: TLSv1.3
slug: immunis
tags:
- Company
- Biotechnology
- Life Sciences
- Therapeutics
- Clinical Trials
- Regenerative Medicine
- Healthcare
- Longevity
- Sarcopenia
website: https://immunisbiomedical.com/
---
