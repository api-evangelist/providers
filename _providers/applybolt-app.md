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
  href: https://artifacts.apis.io/applybolt-app/llms/applybolt-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/applybolt-app-llms.txt
- group: other
  href: https://artifacts.apis.io/applybolt-app/hosts/applybolt-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/applybolt-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/applybolt-app/vendors/applybolt-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/applybolt-app-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.applybolt.app/signin
- group: auth
  href: https://artifacts.apis.io/applybolt-app/security/applybolt-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/applybolt-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.applybolt.app/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.applybolt.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.applybolt.app/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.applybolt.app/blog
- group: docs
  title: ''
  type: Documentation
  url: https://www.applybolt.app/guide
- group: start
  title: ''
  type: GettingStarted
  url: https://www.applybolt.app/start
- group: commercial
  href: https://artifacts.apis.io/applybolt-app/terms/applybolt-app-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/applybolt-app-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/applybolt-app/privacy/applybolt-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/applybolt-app-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/applybolt-app/eligibility/applybolt-app-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/applybolt-app-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/applybolt-app/ai-preferences/applybolt-app-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/applybolt-app-ai-preferences.yml
coverage:
  checked: '2026-11-01'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite probing known API hosts.
  evidence:
  - status: 403
    url: https://api.applybolt.app/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: ApplyBolt is an AI-powered job search platform that automates resume building, job application submissions, and follow‑up communications. Users can create tailored resumes, discover job listings, and let the service apply on their behalf across multiple employer sites, delivering confirmations to their inbox. The platform also offers tools like LinkedIn email finding, visa sponsorship filtering, and interview scheduling assistance, aiming to streamline the entire hiring process for candidates ranging from new graduates to experienced professionals.
image: https://www.applybolt.app/opengraph-image.jpg?opengraph-image.850c18b2.jpg
layout: provider
modified: '2026-11-01'
name: ApplyBolt
nav: Providers
network: true
overview: 'ApplyBolt is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Job Search, Resume Automation, Careers, and Hiring.


  ApplyBolt''s developer surface includes engineering blog, documentation, getting-started guide, and 12 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 18.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.37
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/applybolt-app/applybolt-app-2026-12-08T192543.png
security:
- kind: domain-security
  name: ApplyBolt Domain Security
  slug: applybolt-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: applybolt-app
tags:
- Artificial Intelligence
- Job Search
- Resume Automation
- Careers
- Hiring
website: https://www.applybolt.app/
---
