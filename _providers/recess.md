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
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://recess.gg/
- group: start
  title: ''
  type: SignUp
  url: https://recess.gg/school/apply
- group: start
  title: ''
  type: Login
  url: https://recess.gg/login
- group: commercial
  title: ''
  type: Pricing
  url: https://recess.gg/school/tuition
- group: auth
  href: https://artifacts.apis.io/recess/well-known/recess-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/recess-security.txt
- group: agent
  href: https://artifacts.apis.io/recess/well-known/recess-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/recess-well-known.yml
- group: auth
  href: https://artifacts.apis.io/recess/security/recess-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/recess-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/recess/security/recess-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/recess-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://recess.gg/.well-known/security.txt
created: '2026-07-17'
description: Recess (Recess Academy, recess.gg) is an online school for gifted and neurodivergent students, including learners with ADHD, dyslexia, autism spectrum, and anxiety. It combines core academics, interest-led classes, small-group coworking sessions with an AI tutor, and a daily community hour, with personalized pacing and world-class mentors. Recess is backed by Bloomberg Beta. As of this enrichment pass the company operates a consumer education web application and publishes no public API, developer portal, SDKs, or OpenAPI surface; the only machine-discoverable surface found is a valid RFC 9116 security.txt with a security contact.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/recess.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.recess.gg over HTTP.
  name: Recess MCP Server
  slug: recess
modified: '2026-07-21'
name: Recess
nav: Providers
network: true
overview: 'Recess is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, Online School, and Neurodivergent Learning.


  Recess'' developer surface includes signup flow, pricing, and 7 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.42
      facet: regulatory
      mean: 18.4
      score: 15.6
      weight: 0.15
    base: 10.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.85
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.3
    operational_transparency: 4.8
  previous_composite: 9.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/recess/recess-2026-09-02T153046.png
security:
- kind: domain-security
  name: Recess Domain Security
  slug: recess-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Recess Vulnerability Disclosure
  slug: recess-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: recess
tags:
- Company
- Education
- EdTech
- Online School
- Neurodivergent Learning
- Gifted Education
- Consumer
website: https://recess.gg/
---
