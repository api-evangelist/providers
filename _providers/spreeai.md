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
- description: SpreeAI provides AI‑powered fashion recommendation APIs as documented in the developer documentation.
  name: SpreeAI API
  slug: spreeai-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/spreeai/llms/spreeai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spreeai-llms.txt
- group: other
  href: https://artifacts.apis.io/spreeai/hosts/spreeai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/spreeai-hosts.yml
- group: build
  href: https://artifacts.apis.io/spreeai/packages/spreeai-packages.yml
  title: ''
  type: SDKs
  url: packages/spreeai-packages.yml
- group: build
  href: https://artifacts.apis.io/spreeai/packages/spreeai-packages.yml
  title: ''
  type: Packages
  url: packages/spreeai-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://spreeai.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://spreeai.com/privacy/
- group: other
  title: ''
  type: Leadership
  url: https://spreeai.com/team
- group: operate
  title: ''
  type: ChangeLog
  url: https://spreeai.com/docs/developers/sdk-2-0/changelog/
- group: start
  title: ''
  type: GettingStarted
  url: https://spreeai.com/docs/developers/quickstart/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/spreeai
- group: auth
  href: https://artifacts.apis.io/spreeai/security/spreeai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spreeai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spreeai.com
- group: docs
  title: ''
  type: Documentation
  url: https://spreeai.com/documentation/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://partnerportal.spreeai.com/
- group: start
  title: ''
  type: SignUp
  url: https://spreeai.com/create-account
- group: company
  title: ''
  type: Blog
  url: https://spreeai.com/blog/
coverage:
  checked: '2026-12-18'
  detail: Developer documentation provides API reference but no machine‑readable OpenAPI, GraphQL, or AsyncAPI spec is published.
  evidence:
  - status: 200
    url: https://spreeai.com/docs/developers/api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: SpreeAI offers an AI‑powered fashion platform that lets shoppers visualize clothing on themselves or a digital twin, compare looks, and curate personal style collections. The service blends online and in‑store experiences, providing real‑time styling assistance and a seamless shopping journey across web and mobile apps.
image: https://spreeai.com/assets/social/always-on-share-20261121.jpg
layout: provider
modified: '2026-12-17'
name: SpreeAI
nav: Providers
network: true
overview: 'SpreeAI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Fashion, Styling, and E-Commerce.


  SpreeAI''s developer surface includes changelog, getting-started guide, documentation, signup flow, engineering blog, and 11 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 22.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.76
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 39.5
    discoverability: 66.1
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SpreeAI Domain Security
  slug: spreeai-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: spreeai
tags:
- Company
- Artificial Intelligence
- Fashion
- Styling
- E-Commerce
- Platform
website: https://spreeai.com
---
