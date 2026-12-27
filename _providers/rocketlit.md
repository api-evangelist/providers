---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/rocketlit/plans/rocketlit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rocketlit-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/rocketlit/llms/rocketlit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rocketlit-llms.txt
- group: auth
  href: https://artifacts.apis.io/rocketlit/well-known/rocketlit-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rocketlit-help-security.txt
- group: agent
  href: https://artifacts.apis.io/rocketlit/well-known/rocketlit-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rocketlit-well-known.yml
- group: other
  href: https://artifacts.apis.io/rocketlit/hosts/rocketlit-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rocketlit-hosts.yml
- group: build
  href: https://artifacts.apis.io/rocketlit/integrations/rocketlit-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/rocketlit-integration-edges.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.rocketlit.com/en/collections/3492856-getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://help.rocketlit.com/
- group: company
  title: ''
  type: Website
  url: https://www.rocketlit.com/
- group: auth
  href: https://artifacts.apis.io/rocketlit/security/rocketlit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rocketlit-domain-security.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rocketlit.com/store/
- group: operate
  title: ''
  type: Support
  url: https://help.rocketlit.com/en/
- group: start
  title: ''
  type: SignUp
  url: https://www.rocketlit.com/signup/pilot.php
- group: start
  title: ''
  type: Login
  url: https://www.rocketlit.com/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rocketlit.com/terms-of-use.php
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rocketlit.com/privacy-policy.php
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rocketlit
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.rocketlit.com/privacy-policy.php
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.rocketlit.com/privacy-policy.php
coverage:
  checked: '2026-12-23'
  detail: RocketLit is a teacher-facing leveled-reading web app whose help center (39 articles indexed in its llms.txt) covers only classroom use and Google Classroom/Clever/ClassLink rostering, with no API docs, and /api and /developers on www.rocketlit.com return 404.
  evidence:
  - status: 200
    url: https://help.rocketlit.com/llms.txt
  - status: 404
    url: https://www.rocketlit.com/api
  - status: 404
    url: https://www.rocketlit.com/developers
  - status: 200
    url: https://www.rocketlit.com/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: RocketLit is a Y Combinator-backed education company whose web app delivers leveled science and history articles to K-12 students, adapting each reading to the student's diagnosed reading level, with annotations, read-aloud, open book quizzes, standards alignment (NGSS, TEKS, NGSSS, NCES) and classroom and school reports for teachers. It operates alongside its sister product InnerOrbit and rosters classes through Google Classroom, Clever and ClassLink. RocketLit publishes no public developer API.
image: https://www.rocketlit.com/favicon.png
layout: provider
modified: '2026-12-23'
name: RocketLit
nav: Providers
network: true
overview: 'RocketLit is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, Literacy, and Reading.


  RocketLit''s developer surface includes getting-started guide, documentation, pricing, support, signup flow, and 14 more developer resources.'
plans:
- name: RocketLit Plans Pricing
  plan_count: 10
  slug: rocketlit-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: RocketLit Rate Limits
  slug: rocketlit-rate-limits
score:
  band: thin
  composite: 26.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 18.4
      score: 22.6
      weight: 0.15
    base: 25.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.56
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 66.1
    operational_transparency: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RocketLit Domain Security
  slug: rocketlit-domain-security
  summary_line: TLSv1.3 · DMARC
slug: rocketlit
tags:
- Company
- Education
- EdTech
- Literacy
- Reading
- Science
- K-12
website: https://www.rocketlit.com/
---
