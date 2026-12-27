---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.nanotronics.co'', ''status'': 307, ''note'': ''declared website redirects to https://cubefabs.com/ — a different registrable domain (nanotronics.co -> cubefabs.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  href: https://artifacts.apis.io/nanotronics/security/nanotronics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nanotronics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nanotronics.co
- group: company
  title: CubeFabs (rebrand)
  type: Website
  url: https://cubefabs.com/
- group: company
  title: News & Resources
  type: Blog
  url: https://cubefabs.com/resources
- group: operate
  title: Contact
  type: Support
  url: https://cubefabs.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cubefabs.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cubefabs.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/nanotronics/terms/nanotronics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nanotronics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nanotronics/privacy/nanotronics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nanotronics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nanotronics/eligibility/nanotronics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nanotronics-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nanotronics/ai-preferences/nanotronics-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nanotronics-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nanotronics/data-license/nanotronics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nanotronics-data-license.yml
created: '2026-07-17'
description: Nanotronics (rebranded to CubeFabs in 2025) builds AI-driven inspection, process-control, and automation systems for advanced industrial manufacturing, with a focus on semiconductors, data centers, EV/automotive, and aerospace/defense. Its "AI factory" platform combines optical imaging, machine learning, and robotics to improve manufacturing precision, yields, and cost efficiency for customers including Hologic, Broadcom, Coherent, and Standard BioTools. Surfaced as a founders-fund portfolio company; no public developer/API surface was found during enrichment.
image: https://cdn.sanity.io/images/vpe6kkg1/production/21519e50c94e174d9c4eef3d1fd03b537dbe5be7-128x128.png
layout: provider
modified: '2026-07-20'
name: Nanotronics
nav: Providers
network: true
overview: 'Nanotronics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, Manufacturing, Artificial Intelligence, and Machine Learning.


  Nanotronics'' developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.84
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nanotronics/nanotronics-2026-08-07T184629.png
security:
- kind: domain-security
  name: Nanotronics Domain Security
  slug: nanotronics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nanotronics
tags:
- Company
- Semiconductors
- Manufacturing
- Artificial Intelligence
- Machine Learning
- Industrial Automation
- Inspection
website: https://www.nanotronics.co
---
