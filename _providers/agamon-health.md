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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://resources.agamonhealth.com/blogs
- group: company
  title: ''
  type: Website
  url: https://agamonhealth.com
- group: operate
  title: ''
  type: Support
  url: https://agamonhealth.com/contact
- group: company
  title: ''
  type: Blog
  url: https://resources.agamonhealth.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/agamonhealth
- group: auth
  href: https://artifacts.apis.io/agamon-health/security/agamon-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agamon-health-domain-security.yml
created: '2026-07-17'
description: Agamon Health is a healthcare AI company that improves imaging patient workflow management through automation across the continuum of care. Its Coordinate platform uses proprietary deep-learning natural language processing (NLP) models, trained on tens of millions of radiology reports, to automatically extract actionable findings from signed radiology reports, determine whether follow-up is needed, and capture modality, body part, and timeframe so radiology teams can automate patient communications, personalize outreach, and track follow-up adherence. Founded in 2018 and headquartered in New York City, Agamon has helped radiology teams increase productivity by up to 30 percent. The company was surfaced as a Seedcamp portfolio company and added to the API Evangelist network; it does not currently publish a public developer API, so this profile captures company identity and domain security rather than API artifacts.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/agamon-health.png
layout: provider
modified: '2026-10-06'
name: Agamon Health
nav: Providers
network: true
overview: 'Agamon Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Radiology, Medical Imaging, and Artificial Intelligence.


  Agamon Health''s developer surface includes engineering blog, support, and 4 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 4.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 12.1
      score: 2.5
      weight: 0.15
    base: 6.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.78
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agamon-health/agamon-health-2026-07-25T181751.png
security:
- kind: domain-security
  name: Agamon Health Domain Security
  slug: agamon-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: agamon-health
tags:
- Company
- Healthcare
- Radiology
- Medical Imaging
- Artificial Intelligence
- Machine Learning
- Natural Language Processing
- Clinical Workflow
- Health Tech
website: https://agamonhealth.com
---
