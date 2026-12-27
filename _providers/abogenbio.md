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
  type: Website
  url: https://abogenbio.com
- group: company
  title: ''
  type: Blog
  url: https://abogenbio.com/company/
- group: operate
  title: ''
  type: Support
  url: https://abogenbio.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://abogenbio.com/clause/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://abogenbio.com/privacy/
- group: auth
  href: https://artifacts.apis.io/abogenbio/security/abogenbio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/abogenbio-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/abogenbio/terms/abogenbio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/abogenbio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/abogenbio/eligibility/abogenbio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/abogenbio-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/abogenbio/data-license/abogenbio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/abogenbio-data-license.yml
created: '2026-07-17'
description: Abogen Biosciences (Suzhou Abogen Biosciences, 苏州艾博生物科技有限公司) is an industry-leading clinical-stage biotech company founded in January 2019 and headquartered in Suzhou, China, dedicated to developing transformative medicines through messenger RNA (mRNA) innovation. The company has built full-scale in-house capabilities spanning the entire mRNA drug-development cycle — protein engineering, mRNA sequence design and synthesis, lipid nanoparticle (LNP) delivery, formulation, and commercial-scale manufacturing — underpinned by proprietary mRNA and nano-delivery technology platforms. Its pipeline covers infectious-disease prevention and tumor immunology, including an EUA-authorized product and multiple clinical-stage candidates. Abogen is a portfolio company of Qiming Venture Partners. This profile was surfaced through the API Evangelist VC-portfolio enrichment pipeline; the company publishes a corporate website but no public developer or API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/abogenbio.png
layout: provider
modified: '2026-07-17'
name: Abogen Biosciences
nav: Providers
network: true
overview: 'Abogen Biosciences is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, mRNA, Pharmaceuticals, and Vaccines.


  Abogen Biosciences'' developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.01
      facet: regulatory
      mean: 12.1
      score: 5.4
      weight: 0.15
    base: 10.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.48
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
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/abogenbio/abogenbio-2026-07-25T181401.png
security:
- kind: domain-security
  name: Abogen Biosciences Domain Security
  slug: abogenbio-domain-security
  summary_line: TLSv1.3
slug: abogenbio
tags:
- Company
- Biotechnology
- mRNA
- Pharmaceuticals
- Vaccines
- Life Sciences
- Drug Development
- Immunology
website: https://abogenbio.com
---
