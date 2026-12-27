---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  href: https://artifacts.apis.io/generalproximity/security/generalproximity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/generalproximity-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.generalproximity.bio
- group: company
  title: ''
  type: Blog
  url: https://generalproximity.substack.com/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/proxbio
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/generalproximity/
- group: company
  title: ''
  type: Careers
  url: https://www.generalproximity.bio/careers
- group: company
  title: ''
  type: News
  url: https://www.generalproximity.bio/news
- group: other
  title: ''
  type: Team
  url: https://www.generalproximity.bio/team
created: '2026-07-17'
description: General Proximity is a biotechnology company pioneering next-generation "proximity medicines" that control biological processes by inducing proximity between molecular targets. Its multi-target OMNITAC platform is used to discover and advance novel therapeutics, including an oncology collaboration with Daiichi Sankyo. The company is backed by investors including Felicis and Y Combinator, and has drawn investment from Freemind and Daewoong Pharmaceutical. This is a company profile in the API Evangelist network; General Proximity is a drug-discovery company and does not publish a public API, developer portal, or machine-readable API artifacts at this time.
image: https://cdn.prod.website-files.com/6733cc83f163165c57c972df/6768b7b8dd575365a0592904_logo_square%20256.png
layout: provider
modified: '2026-07-19'
name: General Proximity
nav: Providers
network: true
overview: 'General Proximity is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Drug Discovery, and Proximity Medicines.


  General Proximity''s developer surface includes engineering blog, product news, and 6 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 5.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.05
  coverage:
    artifact_dirs: 5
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
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 4.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/generalproximity/generalproximity-2026-07-25T215557.png
security:
- kind: domain-security
  name: General Proximity Domain Security
  slug: generalproximity-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: generalproximity
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Drug Discovery
- Proximity Medicines
- Oncology
- Therapeutics
- Life Sciences
website: https://www.generalproximity.bio
---
