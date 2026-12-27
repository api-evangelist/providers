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
api_count: 1
apis:
- description: Otus provides a K‑12 education platform with data analytics and assessment tools.
  name: Otus API
  slug: otus-api
artifact_total: 2
common:
- group: operate
  href: https://artifacts.apis.io/otus/changelog/otus-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/otus-changelog.yml
- group: design
  href: https://artifacts.apis.io/otus/conformance/otus-conformance.yml
  title: ''
  type: Conformance
  url: conformance/otus-conformance.yml
- group: agent
  href: https://artifacts.apis.io/otus/llms/otus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/otus-llms.txt
- group: auth
  href: https://artifacts.apis.io/otus/well-known/otus-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/otus-help-security.txt
- group: agent
  href: https://artifacts.apis.io/otus/well-known/otus-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/otus-well-known.yml
- group: other
  href: https://artifacts.apis.io/otus/hosts/otus-hosts.yml
  title: ''
  type: Hosts
  url: hosts/otus-hosts.yml
- group: other
  href: https://artifacts.apis.io/otus/vendors/otus-vendors.yml
  title: ''
  type: Vendors
  url: vendors/otus-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://otus.com/terms-conditions?hsLang=en
- group: operate
  title: ''
  type: Support
  url: https://help.otus.com/en/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.otus.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://otus.com/privacy-policy?hsLang=en
- group: company
  title: ''
  type: Newsroom
  url: https://otus.com/resources/press
- group: company
  title: ''
  type: Blog
  url: https://otus.com/resources/blog
- group: start
  title: ''
  type: GettingStarted
  url: http://help.otus.com/en/articles/1460955-getting-started-guide-for-main-admins
- group: docs
  title: ''
  type: Documentation
  url: https://help.otus.com/
- group: auth
  href: https://artifacts.apis.io/otus/security/otus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/otus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://otus.com
coverage:
  checked: '2026-12-18'
  detail: OpenAPI spec not found at https://api.otus.com/openapi.json (404) and no other machine‑readable contract discovered despite documentation pages.
  evidence:
  - status: 404
    url: https://api.otus.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-18'
description: Otus provides a comprehensive K‑12 education platform that unifies assessments, grading, data analytics, progress monitoring, and AI‑driven insights. Schools and districts use Otus to collect and analyze student performance data, streamline reporting, and support personalized learning pathways. The solution includes tools for curriculum alignment, standards‑based grading, professional learning communities, and family engagement, helping educators make data‑informed decisions and improve outcomes across the learning continuum.
image: https://otus.com/hubfs/logos/9034b41a-2148-4333-8870-876a6f6861dc-0-2favicon-Otus-Logo-O.png
layout: provider
modified: '2026-12-18'
name: Otus
nav: Providers
network: true
overview: 'Otus is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Education, K-12, Assessment, Data Analytics, and Learning Platform.


  Otus'' developer surface includes changelog, support, engineering blog, getting-started guide, documentation, and 12 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 22.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 18.4
      score: 22.0
      weight: 0.15
    base: 21.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.15
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 76.8
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.2
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Otus Domain Security
  slug: otus-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: otus
tags:
- Education
- K-12
- Assessment
- Data Analytics
- Learning Platform
- Company
website: https://otus.com
---
