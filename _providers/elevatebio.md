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
  href: https://artifacts.apis.io/elevatebio/security/elevatebio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elevatebio-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/elevatebio/llms/elevatebio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/elevatebio-llms.txt
- group: agent
  href: https://artifacts.apis.io/elevatebio/well-known/elevatebio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/elevatebio-well-known.yml
- group: company
  title: ''
  type: Website
  url: https://www.elevate.bio
- group: company
  title: ''
  type: About
  url: https://elevate.bio/about/
- group: company
  title: ''
  type: Blog
  url: https://elevate.bio/elevated-insights/
- group: company
  title: ''
  type: Careers
  url: https://elevate.bio/about/careers/
- group: operate
  title: ''
  type: Support
  url: https://elevate.bio/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://elevate.bio/privacy-cookie-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/elevatebio
- group: other
  href: https://artifacts.apis.io/elevatebio/privacy/elevatebio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/elevatebio-privacy-policy.yml
created: '2026-07-17'
description: ElevateBio is an advanced therapies technology company and contract development and manufacturing organization (CDMO) for cell and gene therapies, headquartered in Waltham, Massachusetts. Through its BaseCamp cGMP manufacturing and process-development business and its centers of excellence, ElevateBio provides end-to-end capabilities spanning gene editing, viral vectors (AAV and lentivirus), mRNA and RNA therapeutics, induced pluripotent stem cells (iPSCs), analytical and process development, and regulatory CMC support, helping partners advance genetic medicines from concept through commercialization. Surfaced as a portfolio company of the SoftBank Vision Fund and profiled in the API Evangelist network, ElevateBio operates as a science- and manufacturing-driven organization rather than a public API provider; this profile captures its identity and domain security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/elevatebio.png
layout: provider
modified: '2026-07-19'
name: ElevateBio
nav: Providers
network: true
overview: 'ElevateBio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Tech, Cell and Gene Therapy, Biotechnology, and CDMO.


  ElevateBio''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 9.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.41
  coverage:
    artifact_dirs: 9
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 8.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/elevatebio/elevatebio-2026-07-25T213137.png
security:
- kind: domain-security
  name: ElevateBio Domain Security
  slug: elevatebio-domain-security
  summary_line: TLSv1.3 · DMARC
slug: elevatebio
tags:
- Company
- Health Tech
- Cell and Gene Therapy
- Biotechnology
- CDMO
- Genetic Medicine
- Manufacturing
- Life Sciences
website: https://www.elevate.bio
---
