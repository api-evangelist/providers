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
- group: agent
  href: https://artifacts.apis.io/miyagi-labs/llms/miyagi-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/miyagi-labs-llms.txt
- group: other
  href: https://artifacts.apis.io/miyagi-labs/hosts/miyagi-labs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/miyagi-labs-hosts.yml
- group: other
  href: https://artifacts.apis.io/miyagi-labs/vendors/miyagi-labs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/miyagi-labs-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://miyagilabs.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://miyagilabs.ai/privacy
- group: start
  title: ''
  type: Login
  url: https://miyagilabs.ai/login
- group: company
  title: ''
  type: Blog
  url: https://miyagilabs.ai/blog
- group: auth
  href: https://artifacts.apis.io/miyagi-labs/security/miyagi-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/miyagi-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://miyagilabs.ai
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://miyagilabs.ai
  reason: no-developer-program
  state: none
created: '2026-12-21'
description: Miyagi Labs provides AI‑native education tools, offering a personal AI tutor and an AI‑powered exam preparation platform that helps students excel on tests such as the SAT and ACT. The service combines adaptive learning, practice exams, and tutoring to deliver personalized study experiences for K‑12 and higher‑education learners.
image: https://miyagilabs.ai/logo.png
layout: provider
modified: '2026-12-21'
name: Miyagi Labs
nav: Providers
network: true
overview: 'Miyagi Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Education, Tutoring, and Exam Prep.


  Miyagi Labs'' developer surface includes engineering blog and 8 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.72
      facet: regulatory
      mean: 18.4
      score: 6.9
      weight: 0.15
    base: 11.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.82
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Miyagi Labs Domain Security
  slug: miyagi-labs-domain-security
  summary_line: TLSv1.3 · DMARC
slug: miyagi-labs
tags:
- Company
- Artificial Intelligence
- Education
- Tutoring
- Exam Prep
website: https://miyagilabs.ai
---
