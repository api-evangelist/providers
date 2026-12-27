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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for GermanExamPro platform, providing access to exam preparation resources and user data. Documentation is available at the Campus page.
  name: GermanExamPro API
  slug: germanexampro-api
artifact_total: 4
common:
- group: auth
  title: ''
  type: Security
  url: https://germanexam.pro/security-policy
- group: commercial
  href: https://artifacts.apis.io/germanexam-pro/plans/germanexam-pro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/germanexam-pro-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/germanexam-pro/llms/germanexam-pro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/germanexam-pro-llms.txt
- group: auth
  href: https://artifacts.apis.io/germanexam-pro/well-known/germanexam-pro-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/germanexam-pro-security.txt
- group: auth
  href: https://artifacts.apis.io/germanexam-pro/well-known/germanexam-pro-germanexam-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/germanexam-pro-germanexam-security.txt
- group: agent
  href: https://artifacts.apis.io/germanexam-pro/well-known/germanexam-pro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/germanexam-pro-well-known.yml
- group: other
  href: https://artifacts.apis.io/germanexam-pro/hosts/germanexam-pro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/germanexam-pro-hosts.yml
- group: other
  href: https://artifacts.apis.io/germanexam-pro/vendors/germanexam-pro-vendors.yml
  title: ''
  type: Vendors
  url: vendors/germanexam-pro-vendors.yml
- group: auth
  href: https://artifacts.apis.io/germanexam-pro/security/germanexam-pro-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/germanexam-pro-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/germanexam-pro/security/germanexam-pro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/germanexam-pro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.germanexam.pro/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.germanexam.pro/pricing
- group: company
  title: ''
  type: AboutUs
  url: https://www.germanexam.pro/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.germanexam.pro/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.germanexam.pro/terms
coverage:
  checked: '2026-11-09'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts are published; only HTML docs are available.
  evidence:
  - status: 200
    url: https://www.germanexam.pro/campus
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: GermanExamPro provides AI‑assisted preparation for German language exams such as TestDaF, Goethe, DSH and telc. Users can practice writing, speaking, reading and listening with instant feedback, guided by experienced examiners. The platform offers free trials, school demos, and integrates with OpenAI for automated grading, aiming to help learners achieve certification levels from B2 to C1. Built by Margarita Votteler, a certified C1 examiner since 2009, the service combines AI tools with human expertise to deliver personalized study plans and real‑time assessment.
image: https://www.germanexam.pro/og-image.png
layout: provider
modified: '2026-11-09'
name: GermanExamPro
nav: Providers
network: true
overview: 'GermanExamPro is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Language Learning, Artificial Intelligence, Exam Preparation, and German.


  GermanExamPro''s developer surface includes pricing and 14 more developer resources.'
plans:
- name: GermanExamPro Plans Pricing
  plan_count: 3
  slug: germanexam-pro-plans-pricing
random_paper: 3
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.14
      facet: regulatory
      mean: 18.4
      score: 19.3
      weight: 0.15
    base: 17.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.86
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/germanexam-pro/germanexam-pro-2026-12-08T211904.png
security:
- kind: domain-security
  name: GermanExamPro Domain Security
  slug: germanexam-pro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: GermanExamPro Vulnerability Disclosure
  slug: germanexam-pro-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: germanexam-pro
tags:
- Education
- Language Learning
- Artificial Intelligence
- Exam Preparation
- German
website: https://www.germanexam.pro/
---
