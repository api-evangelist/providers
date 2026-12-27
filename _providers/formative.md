---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Formative platform, providing endpoints for assessments and classroom data.
  name: Formative API
  slug: formative-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/formative/plans/formative-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/formative-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/formative/llms/formative-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/formative-llms.txt
- group: auth
  href: https://artifacts.apis.io/formative/well-known/formative-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/formative-help-security.txt
- group: agent
  href: https://artifacts.apis.io/formative/well-known/formative-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/formative-well-known.yml
- group: other
  href: https://artifacts.apis.io/formative/hosts/formative-hosts.yml
  title: ''
  type: Hosts
  url: hosts/formative-hosts.yml
- group: other
  href: https://artifacts.apis.io/formative/vendors/formative-vendors.yml
  title: ''
  type: Vendors
  url: vendors/formative-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.formative.com/plans
- group: company
  title: ''
  type: Newsroom
  url: https://www.formative.com/about/newsroom
- group: start
  title: ''
  type: Login
  url: https://app.formative.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.formative.com/whats-new
- group: auth
  href: https://artifacts.apis.io/formative/security/formative-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/formative-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.formative.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.formative.com/resource-center
- group: start
  title: ''
  type: GettingStarted
  url: https://www.formative.com/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.formative.com/blog
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.formative.com/en/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.formative.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://goformative.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.formative.com/terms
coverage:
  checked: '2026-12-02'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract was found despite public documentation.
  evidence:
  - status: 200
    url: https://www.formative.com/getting-started
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Formative provides a digital assessment platform for educators, enabling teachers to create interactive assignments, quizzes, and real‑time feedback for students. The service supports a range of content types, integrates with learning management systems, and offers analytics to track student performance and engagement across classroom and remote learning environments.
image: https://cdn.prod.website-files.com/605fdb6b57d00c47e806a2dd/688a62bdd3c1b119b94e226b__metadata-thumbnail_homepage-shareimage.avif
layout: provider
modified: '2026-12-01'
name: Formative
nav: Providers
network: true
overview: 'Formative is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Assessment, Real-time feedback, Learning Analytics, and Classroom.


  Formative''s developer surface includes pricing, changelog, documentation, getting-started guide, engineering blog, and 14 more developer resources.'
plans:
- name: Formative Plans Pricing
  plan_count: 3
  slug: formative-plans-pricing
random_paper: 13
score:
  band: thin
  composite: 32.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.69
      facet: regulatory
      mean: 18.4
      score: 23.0
      weight: 0.15
    base: 31.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.13
  coverage:
    artifact_dirs: 13
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 85.7
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/formative/formative-2026-12-08T210454.png
security:
- kind: domain-security
  name: Formative Domain Security
  slug: formative-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: formative
tags:
- Education
- Assessment
- Real-time feedback
- Learning Analytics
- Classroom
website: https://www.formative.com/
---
