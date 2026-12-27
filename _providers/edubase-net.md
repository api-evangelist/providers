---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: EduBase provides a unified online education and testing platform with quizzes, exams, courses, and analytics.
  name: EduBase API
  slug: edubase-api
artifact_total: 5
asyncapis:
- description: ''
  name: Edubase Net Webhooks
  slug: edubase-net-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/edubase-net/well-known/edubase-net-edubase-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/edubase-net-edubase-security.txt
- group: design
  href: https://artifacts.apis.io/edubase-net/asyncapi/edubase-net-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/edubase-net-webhooks.yml
- group: build
  href: https://artifacts.apis.io/edubase-net/cli/edubase-net-cli.yml
  title: ''
  type: CLI
  url: cli/edubase-net-cli.yml
- group: auth
  href: https://artifacts.apis.io/edubase-net/security/edubase-net-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/edubase-net-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/edubase-net/authentication/edubase-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/edubase-net-authentication.yml
- group: agent
  href: https://artifacts.apis.io/edubase-net/llms/edubase-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/edubase-net-llms.txt
- group: auth
  href: https://artifacts.apis.io/edubase-net/well-known/edubase-net-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/edubase-net-www-security.txt
- group: auth
  href: https://artifacts.apis.io/edubase-net/well-known/edubase-net-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/edubase-net-security.txt
- group: agent
  href: https://artifacts.apis.io/edubase-net/well-known/edubase-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/edubase-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/edubase-net/hosts/edubase-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/edubase-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/edubase-net/vendors/edubase-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/edubase-net-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.edubase.net/page/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://help.edubase.net/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.edubase.net
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.edubase.net/page/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.edubase.net/news
- group: start
  title: ''
  type: Login
  url: https://www.edubase.net/page/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.edubase.net/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.edubase.net/getting-started/1-registering-to-edubase/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.edubase.net/
- group: auth
  href: https://artifacts.apis.io/edubase-net/security/edubase-net-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/edubase-net-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/edubase-net/security/edubase-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/edubase-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://edubase.net/
coverage:
  checked: '2026-11-06'
  detail: Developer portal pages render only via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://developer.edubase.net/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-06'
description: EduBase offers a unified online education and testing system for companies, schools, and educators. It provides quizzes, exams, courses, videos, SCORM learning materials, and competency management, supporting multiple languages and AI-assisted content creation.
image: https://static.edubase.net/media/brand/social/opengraph.jpg
layout: provider
modified: '2026-11-06'
name: EduBase
nav: Providers
network: true
overview: 'EduBase is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Education, LMS, E-Learning, and Company.


  The EduBase catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  EduBase''s developer surface includes CLI, authentication, support, getting-started guide, documentation, and 18 more developer resources.'
random_paper: 21
score:
  band: thin
  composite: 37.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.52
      facet: regulatory
      mean: 18.4
      score: 28.5
      weight: 0.15
    base: 36.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.87
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 51.2
    discoverability: 67.9
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 28.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: EduBase Authentication
  slug: edubase-net-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: EduBase Domain Security
  slug: edubase-net-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: EduBase Vulnerability Disclosure
  slug: edubase-net-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: edubase-net
tags:
- Education
- LMS
- E-Learning
- Company
website: https://edubase.net/
---
