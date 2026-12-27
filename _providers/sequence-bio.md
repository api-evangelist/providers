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
  href: https://artifacts.apis.io/sequence-bio/security/sequence-bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sequence-bio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sequencebio.com/
- group: company
  title: ''
  type: About
  url: https://www.sequencebio.com/about-us
- group: other
  title: ''
  type: Research
  url: https://www.sequencebio.com/research
- group: company
  title: ''
  type: Partnerships
  url: https://www.sequencebio.com/partnerships
- group: company
  title: ''
  type: Blog
  url: https://www.sequencebio.com/insights
- group: operate
  title: ''
  type: Support
  url: https://www.sequencebio.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sequencebio.com/privacy-policy
- group: other
  href: https://artifacts.apis.io/sequence-bio/privacy/sequence-bio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sequence-bio-privacy-policy.yml
created: '2026-07-17'
description: Sequence Bio is a life sciences and population genomics company based in St. John's, Newfoundland and Labrador, Canada, focused on discovering the genetic causes of disease to power the development of new medicines. The company leverages the founder-effect genetics of the Newfoundland and Labrador population, running a large-scale Study of the Genetic Causes of Inherited Disease to identify novel drug targets and predictors of treatment response for pharmaceutical partners. Surfaced as a portfolio company of DCVC and profiled in the API Evangelist network; the company publishes a corporate and research website but does not currently expose a public developer program, API, or documentation surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sequence-bio.png
layout: provider
modified: '2026-07-21'
name: Sequence Bio
nav: Providers
network: true
overview: 'Sequence Bio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Genomics, Life Sciences, Biotechnology, and Population Genetics.


  Sequence Bio''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 12.1
      score: 5.7
      weight: 0.15
    base: 8.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.82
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sequence-bio/sequence-bio-2026-09-02T154938.png
security:
- kind: domain-security
  name: Sequence Bio Domain Security
  slug: sequence-bio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sequence-bio
tags:
- Company
- Genomics
- Life Sciences
- Biotechnology
- Population Genetics
- Drug Discovery
- Healthcare
- Research
website: https://www.sequencebio.com/
---
