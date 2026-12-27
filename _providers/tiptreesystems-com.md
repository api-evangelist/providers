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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Research infrastructure for machine learning: a free assistant for researchers, offering free APIs for Althea, Lacuna, and the Agent Runtime.'
  name: Tiptree Systems API
  slug: tiptree-systems-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/tiptreesystems-com/llms/tiptreesystems-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tiptreesystems-com-llms.txt
- group: other
  href: https://artifacts.apis.io/tiptreesystems-com/hosts/tiptreesystems-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tiptreesystems-com-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://althea.tiptreesystems.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tiptreesystems
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.tiptreesystems.com/
- group: auth
  href: https://artifacts.apis.io/tiptreesystems-com/security/tiptreesystems-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tiptreesystems-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tiptreesystems.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tiptreesystems.com
- group: company
  title: ''
  type: Blog
  url: https://tiptreesystems.com/blog
- group: company
  title: ''
  type: About
  url: https://tiptreesystems.com/about
- group: other
  title: ''
  type: Research
  url: https://tiptreesystems.com/research
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tiptreesystems.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tiptreesystems.com/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://tiptreesystems.com/contact
coverage:
  checked: '2026-11-26'
  detail: Docs are rendered via JavaScript and no machine‑readable OpenAPI/GraphQL spec was found.
  evidence:
  - status: 200
    url: https://docs.tiptreesystems.com/what-is
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-26'
description: Tiptree Systems provides free infrastructure for AI research, enabling researchers to publish, collaborate, and run experiments together. Their platform includes the Althea research assistant, the Lacuna open commons of millions of papers, and an always‑on agent runtime, all offered at no cost to the research community.
image: https://tiptreesystems.com/public/assets/homepage/48835203fa68ea59/og-card.jpg
layout: provider
modified: '2026-11-26'
name: Tiptree Systems
nav: Providers
network: true
overview: 'Tiptree Systems is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Research, Open Source, Infrastructure, and Community.


  Tiptree Systems'' developer surface includes documentation, engineering blog, and 12 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 16.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.86
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.9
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
security:
- kind: domain-security
  name: Tiptree Systems Domain Security
  slug: tiptreesystems-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tiptreesystems-com
tags:
- Artificial Intelligence
- Research
- Open Source
- Infrastructure
- Community
website: https://tiptreesystems.com/
---
