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
  url: https://alumebiosciences.com/
- group: company
  title: ''
  type: About
  url: https://alumebiosciences.com/about-us/
- group: company
  title: ''
  type: Blog
  url: https://alumebiosciences.com/news/
- group: operate
  title: ''
  type: Contact
  url: https://alumebiosciences.com/contact/
- group: company
  title: ''
  type: Careers
  url: https://alumebiosciences.com/careers/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/alumebioscience
- group: company
  title: ''
  type: Instagram
  url: https://instagram.com/alumebiosciences
- group: auth
  href: https://artifacts.apis.io/alume-biosciences/security/alume-biosciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alume-biosciences-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/alume-biosciences/llms/alume-biosciences-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alume-biosciences-llms.txt
coverage:
  checked: '2026-08-06'
  detail: Alume Biosciences is a clinical-stage drug developer whose entire web presence is a five-page WordPress marketing site (about, news, careers, contact) with no developer, API or documentation section anywhere in its sitemap; the only machine-readable endpoint on the host is the default WordPress /wp-json/ CMS route index, which is site infrastructure and not a published API product.
  evidence:
  - status: 404
    url: https://alumebiosciences.com/openapi.json
  - status: 404
    url: https://alumebiosciences.com/.well-known/agent-card.json
  - status: 404
    url: https://alumebiosciences.com/llms.txt
  - status: 200
    url: https://alumebiosciences.com/wp-sitemap-posts-page-1.xml
  - status: 404
    url: https://github.com/alumebio
  reason: not-a-software-company
  state: none
created: '2026-08-06'
description: 'Alume Biosciences is a clinical-stage biotechnology company in La Jolla, California, developing nerve-targeted fluorescent agents for precision surgery. Its lead candidate, bevonescein (ALM-488) — a peptide-dye conjugate co-invented by the late Nobel Laureate Dr. Roger Tsien and surgeon Dr. Quyen Nguyen — is administered intravenously roughly an hour before an operation so surgeons can see nerves illuminated in the surgical field and avoid inadvertent nerve injury. The compound has FDA Fast Track designation, is in Phase 3 pivotal trials in head-and-neck surgery, and the company has stated it plans a New Drug Application submission in 2026. Alume is a drug developer, not a software vendor: it publishes no developer program, API, SDK or machine-readable specification.'
image: https://alumebiosciences.com/wp-content/uploads/2019/08/apple-icon-180x180.png
layout: provider
modified: '2026-08-06'
name: Alume Biosciences
nav: Providers
network: true
overview: 'Alume Biosciences is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Life Sciences, Pharmaceuticals, and Clinical Trials.


  Alume Biosciences'' developer surface includes engineering blog and 8 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.6
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.6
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
screenshot: https://apis.io/screenshots/alume-biosciences/alume-biosciences-2026-08-07T161259.png
security:
- kind: domain-security
  name: Alume Biosciences Domain Security
  slug: alume-biosciences-domain-security
  summary_line: TLSv1.3
slug: alume-biosciences
tags:
- Company
- Biotechnology
- Life Sciences
- Pharmaceuticals
- Clinical Trials
- Surgery
- Medical Imaging
- Health
website: https://alumebiosciences.com/
---
