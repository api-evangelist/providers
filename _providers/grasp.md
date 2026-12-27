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
    mcp_server: verified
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
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://grasp.study/
- group: commercial
  title: ''
  type: Pricing
  url: https://paths.grasp.study/plans
- group: start
  title: ''
  type: SignUp
  url: https://paths.grasp.study/sign-up
- group: start
  title: ''
  type: Login
  url: https://paths.grasp.study/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://paths.grasp.study/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://paths.grasp.study/privacy
- group: operate
  title: ''
  type: Support
  url: https://docs.grasp.study/membership-faqs
- group: agent
  href: https://artifacts.apis.io/grasp/llms/grasp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/grasp-llms.txt
- group: auth
  href: https://artifacts.apis.io/grasp/security/grasp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grasp-domain-security.yml
created: '2026-07-17'
description: Grasp is a members-based, AI-powered learning platform based in London, England that builds personalized, AI-curated short courses. Learners discuss a goal with an AI mentor, which co-creates a syllabus and assembles a structured "learning path" from the clearest, most credible resources on the web - organized into focused, roughly hour-long lessons with clear outcomes and practice exercises. Grasp is delivered as a client-rendered React single-page app with a 14-day free trial and a single monthly membership; a selection of public courses and lessons is browsable without an account, and a sister product, Grasp Concepts, lives at concepts.grasp.study. Surfaced as a portfolio company of balderton-capital and point-nine.
image: https://storage.googleapis.com/grasp-assets/images/opengraph/og-grasp.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.grasp.study over HTTP.
  name: grasp MCP Server
  slug: grasp
modified: '2026-07-19'
name: grasp
nav: Providers
network: true
overview: 'grasp is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, E-Learning, Artificial Intelligence, and EdTech.


  grasp''s developer surface includes pricing, signup flow, support, and 6 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.57
      facet: regulatory
      mean: 18.4
      score: 7.9
      weight: 0.15
    base: 14.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.44
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 12.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/grasp/grasp-2026-07-25T220246.png
security:
- kind: domain-security
  name: grasp Domain Security
  slug: grasp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: grasp
tags:
- Company
- Education
- E-Learning
- Artificial Intelligence
- EdTech
- Online Courses
- Personalized Learning
website: https://grasp.study/
---
