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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://www.mentimeter.com/blog
- group: company
  title: ''
  type: Website
  url: https://mentimeter.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mentimeter.com/pricing
- group: build
  title: ''
  type: Integrations
  url: https://www.mentimeter.com/integrations
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Mentimeter
- group: auth
  href: https://artifacts.apis.io/mentimeter/security/mentimeter-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mentimeter-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://www.mentimeter.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/mentimeter/well-known/mentimeter-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mentimeter-security.txt
- group: agent
  href: https://artifacts.apis.io/mentimeter/well-known/mentimeter-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mentimeter-well-known.yml
- group: auth
  href: https://artifacts.apis.io/mentimeter/security/mentimeter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mentimeter-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mentimeter/security/mentimeter-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mentimeter-vulnerability-disclosure.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://mentimeter.com/.well-known/agent-skills/index.json
created: '2026-07-17'
description: Mentimeter is a Swedish audience-engagement and interactive-presentation platform used to run live polls, quizzes, word clouds, ranking, open-ended questions and Q&A during meetings, classrooms and events, with results updating in real time as participants respond from their phones. Founded in Stockholm in 2014, it is used across education and enterprise for interactive presentations and workshops. Mentimeter does not publish a public developer REST API; its extensibility surface is delivered through LMS integrations (Canvas, Blackboard, Moodle, Brightspace via LTI), presentation add-ins (PowerPoint, Microsoft Teams, Zoom) and SSO, rather than a documented HTTP API. This profile was surfaced as a 500 Global portfolio company and enriched by the API Evangelist pipeline against its public developer, security and trust surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mentimeter.png
layout: provider
modified: '2026-10-06'
name: Mentimeter
nav: Providers
network: true
overview: 'Mentimeter is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Presentations, Audience Engagement, Live Polling, and Quizzes.


  Mentimeter''s developer surface includes engineering blog, pricing, and 10 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 18.4
      score: 20.2
      weight: 0.15
    base: 11.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.75
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 8.6
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 11.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mentimeter/mentimeter-2026-08-07T172530.png
security:
- kind: domain-security
  name: Mentimeter Domain Security
  slug: mentimeter-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Mentimeter Vulnerability Disclosure
  slug: mentimeter-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Mentimeter Trust Center
  slug: mentimeter-trust-center
  summary_line: GDPR
slug: mentimeter
tags:
- Company
- Presentations
- Audience Engagement
- Live Polling
- Quizzes
- Surveys
- Interactive Presentations
- Education
- Sweden
website: https://mentimeter.com
---
