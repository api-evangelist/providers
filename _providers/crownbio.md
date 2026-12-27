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
  url: https://blog.crownbio.com/rss.xml
- group: auth
  href: https://artifacts.apis.io/crownbio/security/crownbio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crownbio-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/crownbio/well-known/crownbio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/crownbio-well-known.yml
- group: company
  title: ''
  type: Website
  url: https://www.crownbio.com
- group: company
  title: ''
  type: Blog
  url: https://blog.crownbio.com
- group: operate
  title: ''
  type: Support
  url: https://www.crownbio.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.crownbio.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.crownbio.com/terms-of-use/
- group: commercial
  href: https://artifacts.apis.io/crownbio/terms/crownbio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/crownbio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/crownbio/privacy/crownbio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/crownbio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/crownbio/eligibility/crownbio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/crownbio-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/crownbio/data-license/crownbio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/crownbio-data-license.yml
created: '2026-07-17'
description: Crown Bioscience (CrownBio) is a global contract research organization (CRO) specializing in translational oncology and immuno-oncology drug discovery. It provides preclinical and translational services to biotech and pharmaceutical companies, including in vitro drug screening (cell lines, organoids, panels), in vivo studies (PDX, CDX, syngeneic and humanized models), DMPK/toxicology, preclinical imaging, and biomarker analysis spanning genomics (NGS, single-cell sequencing), proteomics, spatial biology, and flow cytometry. CrownBio also operates public web-browsable cancer-model databases — a PDX Model Database (2,500+ models), an Organoid Models Database (600+ models), an IO Murine Models Database, and a Cell Line / CDX Database — searchable through a Multi-Model Search interface. There is no public developer API or programmatic data access; the databases are web interfaces. This profile was surfaced as a portfolio company of Qiming Venture Partners and enriched by the API
  Evangelist pipeline.
image: https://www.crownbio.com/hubfs/Logos/crown-logo-symbol-1-400x551.png
layout: provider
modified: '2026-10-06'
name: crownbio
nav: Providers
network: true
overview: 'crownbio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Contract Research Organization, Oncology, Drug Discovery, and Preclinical.


  crownbio''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.67
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/crownbio/crownbio-2026-07-25T210815.png
security:
- kind: domain-security
  name: crownbio Domain Security
  slug: crownbio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: crownbio
tags:
- Company
- Contract Research Organization
- Oncology
- Drug Discovery
- Preclinical
- Biotechnology
- Life Sciences
- Cancer Models
website: https://www.crownbio.com
---
