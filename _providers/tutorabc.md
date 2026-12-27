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
  url: https://www.tutorabc.com/site/zh-tw
- group: company
  title: ''
  type: Blog
  url: https://www.tutorabc.com/blog/
- group: operate
  title: ''
  type: HelpCenter
  url: https://faq.tutorabc.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.tutorabc.com/site/zh-hk
- group: agent
  href: https://artifacts.apis.io/tutorabc/llms/tutorabc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tutorabc-llms.txt
- group: agent
  href: https://artifacts.apis.io/tutorabc/well-known/tutorabc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tutorabc-well-known.yml
- group: auth
  href: https://artifacts.apis.io/tutorabc/security/tutorabc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tutorabc-domain-security.yml
created: '2026-07-17'
description: TutorABC (formerly iTutorGroup) is a Taiwan-headquartered online language-learning platform offering live one-on-one and small-group English and Chinese instruction to learners worldwide. Courses span conversational and business English, Mandarin Chinese, certification-exam prep, and study-abroad advising, delivered through a proprietary web and mobile classroom with matched tutors and partnerships with institutions such as Oxford and Cambridge. The company runs consumer learning sites alongside separate portals for tutor recruitment, learning consultants, and interviewer/onboarding workflows. TutorABC is a portfolio company of Qiming Venture Partners. It publishes no public developer API; this profile captures the company identity, its agent-facing llms.txt, and its domain-security posture surfaced by the enrichment pipeline.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tutorabc.png
layout: provider
modified: '2026-07-21'
name: TutorABC
nav: Providers
network: true
overview: 'TutorABC is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, E-Learning, Language Learning, and EdTech.


  TutorABC''s developer surface includes engineering blog, signup flow, and 5 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 6.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.43
      facet: regulatory
      mean: 18.4
      score: 2.2
      weight: 0.15
    base: 9.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.63
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - taiwan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 6.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tutorabc/tutorabc-2026-10-11T131306.png
security:
- kind: domain-security
  name: TutorABC Domain Security
  slug: tutorabc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tutorabc
tags:
- Company
- Education
- E-Learning
- Language Learning
- EdTech
- Consumer
website: https://www.tutorabc.com/site/zh-tw
---
