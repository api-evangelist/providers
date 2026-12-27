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
- description: API documentation for Knowunity's AI tutoring platform, covering endpoints for AI chat, flashcards, quizzes, study plans, and mock exams.
  name: Knowunity API
  slug: knowunity-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/knowunity/security/knowunity-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/knowunity-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/knowunity/llms/knowunity-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/knowunity-llms.txt
- group: auth
  href: https://artifacts.apis.io/knowunity/well-known/knowunity-sk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/knowunity-sk-security.txt
- group: auth
  href: https://artifacts.apis.io/knowunity/well-known/knowunity-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/knowunity-security.txt
- group: auth
  href: https://artifacts.apis.io/knowunity/well-known/knowunity-sa-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/knowunity-sa-security.txt
- group: auth
  href: https://artifacts.apis.io/knowunity/well-known/knowunity-qa-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/knowunity-qa-security.txt
- group: auth
  href: https://artifacts.apis.io/knowunity/well-known/knowunity-om-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/knowunity-om-security.txt
- group: auth
  href: https://artifacts.apis.io/knowunity/well-known/knowunity-kw-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/knowunity-kw-security.txt
- group: auth
  href: https://artifacts.apis.io/knowunity/well-known/knowunity-do-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/knowunity-do-security.txt
- group: auth
  href: https://artifacts.apis.io/knowunity/well-known/knowunity-bh-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/knowunity-bh-security.txt
- group: auth
  href: https://artifacts.apis.io/knowunity/well-known/knowunity-ba-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/knowunity-ba-security.txt
- group: auth
  href: https://artifacts.apis.io/knowunity/well-known/knowunity-ae-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/knowunity-ae-security.txt
- group: agent
  href: https://artifacts.apis.io/knowunity/well-known/knowunity-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/knowunity-well-known.yml
- group: other
  href: https://artifacts.apis.io/knowunity/hosts/knowunity-hosts.yml
  title: ''
  type: Hosts
  url: hosts/knowunity-hosts.yml
- group: other
  href: https://artifacts.apis.io/knowunity/vendors/knowunity-vendors.yml
  title: ''
  type: Vendors
  url: vendors/knowunity-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://knowunity.com/legal/tos-knower
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://knowunity.com/legal/privacy
- group: company
  title: ''
  type: Blog
  url: https://knowunity.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://knowunity.com/help/account-and-login/do-i-have-to-add-a-phone-number-during-setup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/knowunity
- group: auth
  href: https://artifacts.apis.io/knowunity/security/knowunity-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/knowunity-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/knowunity/security/knowunity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/knowunity-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://knowunity.com
- group: docs
  title: ''
  type: Documentation
  url: https://knowunity.com/help/ai-and-study-tools
- group: operate
  title: ''
  type: Support
  url: https://knowunity.com/help/subscriptions-and-billing
coverage:
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://knowunity.com/help/ai-and-study-tools
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-05'
description: Knowunity provides an AI‑powered daily companion that helps students improve their grades and reduce stress. The platform offers 24/7 tutoring across a wide range of subjects—including mathematics, sciences, languages, and humanities—through AI chat, flashcards, quizzes, study plans, and mock exams. Users can access personalized study resources, track progress, and prepare for exams with interactive tools, all aimed at making learning more effective and accessible.
image: https://static.knowunity.com/assets/knowunity-share-preview-5ddaf43b.png
layout: provider
modified: '2026-12-05'
name: Knowunity
nav: Providers
network: true
overview: 'Knowunity is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Artificial Intelligence, Tutoring, and Learning.


  Knowunity''s developer surface includes engineering blog, getting-started guide, documentation, support, and 21 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 18.4
      score: 21.4
      weight: 0.15
    base: 18.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.79
  coverage:
    artifact_dirs: 11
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
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 21.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/knowunity/knowunity-2026-12-08T223150.png
security:
- kind: domain-security
  name: Knowunity Domain Security
  slug: knowunity-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Knowunity Vulnerability Disclosure
  slug: knowunity-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: knowunity
tags:
- Company
- Education
- Artificial Intelligence
- Tutoring
- Learning
website: https://knowunity.com
---
