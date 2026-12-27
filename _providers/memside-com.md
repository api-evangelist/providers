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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Memside Agentic Access
  operation_count: 31
  slug: memside-com-agentic-access
  summary_line: 31 operations · 13 acting
api_count: 1
apis:
- baseURL: https://api.memside.com
  baseurl_source: declared
  description: The Context API from Memside — 3 operation(s) for context.
  name: Memside Context API
  slug: memside-com-context-api
- baseURL: https://api.memside.com
  baseurl_source: declared
  description: The Library API from Memside — 5 operation(s) for library.
  name: Memside Library API
  slug: memside-com-library-api
- baseURL: https://api.memside.com
  baseurl_source: declared
  description: The Memories API from Memside — 7 operation(s) for memories.
  name: Memside Memories API
  slug: memside-com-memories-api
- baseURL: https://api.memside.com
  baseurl_source: declared
  description: The Subjects API from Memside — 9 operation(s) for subjects.
  name: Memside Subjects API
  slug: memside-com-subjects-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/memside-com/agentic-access/memside-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/memside-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/memside-com/rules/memside-com-rules.yml
  title: ''
  type: Spectral
  url: rules/memside-com-rules.yml
- group: design
  href: https://artifacts.apis.io/memside-com/conventions/memside-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/memside-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/memside-com/conventions/memside-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/memside-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/memside-com/authentication/memside-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/memside-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/memside-com/errors/memside-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/memside-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/memside-com/conformance/memside-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/memside-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/memside-com/llms/memside-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/memside-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/memside-com/well-known/memside-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/memside-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/memside-com/hosts/memside-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/memside-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/memside-com/vendors/memside-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/memside-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/memside-com/packages/memside-com-packages.yml
  title: ''
  type: SDKs
  url: packages/memside-com-packages.yml
- group: build
  href: https://artifacts.apis.io/memside-com/packages/memside-com-packages.yml
  title: ''
  type: Packages
  url: packages/memside-com-packages.yml
- group: docs
  title: ''
  type: APIReference
  url: https://docs.memside.com/developers/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.memside.com/getting-started/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.memside.com</span
- group: auth
  href: https://artifacts.apis.io/memside-com/security/memside-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/memside-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.memside.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.memside.com/
- group: company
  title: ''
  type: Blog
  url: https://www.memside.com/blog
- group: operate
  title: ''
  type: Changelog
  url: https://www.memside.com/changelog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.memside.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.memside.com/terms
created: '2026-11-18'
description: Memside provides an AI continuity and memory hub that stores reusable context such as checkpoints, operating rules, tasks, and project notes. It enables users and developers to preserve and transfer AI session state across models, tools, and devices without rebuilding background prompts, improving efficiency and reducing repetitive prompting. The platform offers a protocol (PMX) for portable memory exchange, a web interface, and APIs for integration with various AI applications.
image: https://www.memside.com/og/memside-default-og.png
layout: provider
modified: '2026-11-18'
name: Memside
nav: Providers
network: true
overview: 'Memside publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Context API, Library API, Memories API, and 1 more. Tagged areas include Artificial Intelligence, Memory, Continuity, Platform, and Company.


  The Memside catalog on APIs.io includes 1 Spectral governance ruleset.


  Memside''s developer surface includes authentication, API reference, getting-started guide, documentation, engineering blog, changelog, and 17 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Memside API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: memside-com-rules
score:
  band: thin
  composite: 37.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.14
  coverage:
    artifact_dirs: 19
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 55.0
    developer_ergonomics: 53.5
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/memside-com/memside-com-2026-12-08T230727.png
security:
- kind: authentication
  name: Memside Authentication
  slug: memside-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Memside Domain Security
  slug: memside-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: memside-com
tags:
- Artificial Intelligence
- Memory
- Continuity
- Platform
- Company
website: https://www.memside.com/
---
