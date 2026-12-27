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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/genial-care/security/genial-care-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/genial-care-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://genialcare.com.br
- group: company
  title: ''
  type: Blog
  url: https://genialcare.com.br/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://genialcare.com.br/politica-de-privacidade
- group: other
  href: https://artifacts.apis.io/genial-care/privacy/genial-care-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/genial-care-privacy-policy.yml
created: '2026-07-17'
description: Genial Care is a Brazilian healthtech network providing multidisciplinary, evidence-based care for children with autism spectrum disorder (ASD) and atypical development up to roughly eight years of age. Founded in 2020 in Sao Paulo, it operates a network of clinics ("Casas Geniais") across Greater Sao Paulo delivering ABA (applied behavior analysis), speech-language therapy, and occupational therapy, alongside family assessments, in-person and online consultations, educational content, and a professional training academy. Care is coordinated through a proprietary mobile app that supports continuous monitoring and family engagement. The company partners with major Brazilian health plans (operadoras), which account for the majority of its revenue, and is backed by General Catalyst. Genial Care operates as a consumer/clinical care provider and does not publish a public developer API surface.
image: https://genialcare.com.br/wp-content/uploads/2023/05/Logo-para-o-site.png
layout: provider
modified: '2026-07-19'
name: Genial Care
nav: Providers
network: true
overview: 'Genial Care is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health, Autism, and Therapy.


  Genial Care''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 8.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.47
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 7.5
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
screenshot: https://apis.io/screenshots/genial-care/genial-care-2026-07-25T215614.png
security:
- kind: domain-security
  name: Genial Care Domain Security
  slug: genial-care-domain-security
  summary_line: TLSv1.3 · DMARC
slug: genial-care
tags:
- Company
- Healthcare
- Health
- Autism
- Therapy
- Digital Health
- Childcare
- Brazil
website: https://genialcare.com.br
---
