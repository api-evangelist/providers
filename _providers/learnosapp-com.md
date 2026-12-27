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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: LearnOS exposes AI-native learning workspace features via a hosted MCP server and CLI, documented at the LearnOS docs site.
  name: LearnOS API
  slug: learnos-api
artifact_total: 3
common:
- group: build
  href: https://artifacts.apis.io/learnosapp-com/cli/learnosapp-com-cli.yml
  title: ''
  type: CLI
  url: cli/learnosapp-com-cli.yml
- group: auth
  href: https://artifacts.apis.io/learnosapp-com/authentication/learnosapp-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/learnosapp-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/learnosapp-com/llms/learnosapp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/learnosapp-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/learnosapp-com/well-known/learnosapp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/learnosapp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/learnosapp-com/hosts/learnosapp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/learnosapp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/learnosapp-com/vendors/learnosapp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/learnosapp-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://learnosapp.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://learnosapp.com/privacy
- group: start
  title: ''
  type: Login
  url: https://learnosapp.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://learnosapp.com/docs
- group: company
  title: ''
  type: Blog
  url: https://learnosapp.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://learnosapp.com/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/learnosapp-com/security/learnosapp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/learnosapp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://learnosapp.com/
coverage:
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://learnosapp.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-15'
description: LearnOS provides an AI-native learning workspace for higher education, enabling learners and teachers to explore catalog courses with integrated AI tools such as Claude, Codex, Cursor, and Gemini. The platform offers free access for both learners and educators, allowing highlighting, summarizing, and customizing lessons through powerful AI assistance, fostering an innovative and collaborative learning environment.
layout: provider
modified: '2026-11-15'
name: LearnOS
nav: Providers
network: true
overview: 'LearnOS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Artificial Intelligence, Learning, and Platform.


  LearnOS''s developer surface includes CLI, authentication, documentation, engineering blog, getting-started guide, and 9 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 20.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.33
      facet: regulatory
      mean: 18.4
      score: 16.2
      weight: 0.15
    base: 20.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.12
  coverage:
    artifact_dirs: 14
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 60.7
    operational_transparency: 0.0
  previous_composite: 20.1
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 16.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/learnosapp-com/learnosapp-com-2026-12-08T224222.png
security:
- kind: authentication
  name: LearnOS Authentication
  slug: learnosapp-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: LearnOS Domain Security
  slug: learnosapp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: learnosapp-com
tags:
- Company
- Education
- Artificial Intelligence
- Learning
- Platform
website: https://learnosapp.com/
---
