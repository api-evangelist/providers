---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    cli: quarter
    consent_identity: signal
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
  score: 2.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/usemycontext-ai/plans/usemycontext-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/usemycontext-ai-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/usemycontext-ai/cli/usemycontext-ai-cli.yml
  title: ''
  type: CLI
  url: cli/usemycontext-ai-cli.yml
- group: agent
  href: https://artifacts.apis.io/usemycontext-ai/llms/usemycontext-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usemycontext-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/usemycontext-ai/hosts/usemycontext-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/usemycontext-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/usemycontext-ai/vendors/usemycontext-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/usemycontext-ai-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/usemycontext
- group: start
  title: ''
  type: GettingStarted
  url: https://usemycontext.ai/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/usemycontext-ai/security/usemycontext-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usemycontext-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usemycontext.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://usemycontext.ai/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://usemycontext.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://usemycontext.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://usemycontext.ai/privacy
- group: company
  title: ''
  type: Blog
  url: https://usemycontext.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://usemycontext.ai/support
- group: company
  title: ''
  type: About
  url: https://usemycontext.ai/about
coverage:
  checked: '2026-11-27'
  detail: Documentation pages are HTML without any published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://usemycontext.ai/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: UseMyContext.ai provides a personal context layer for AI applications, allowing users to store their profile, files, and AI-learned data in a private, portable hub. The service connects to multiple AI assistants such as Claude and ChatGPT, enabling seamless context sharing across platforms. It offers free and paid plans with varying storage limits and integration options, emphasizing privacy, user control, and easy revocation of access. The platform is built on the Model Context Protocol (MCP) and includes SDKs for developers.
image: https://usemycontext.ai/og-default.png?v=4
layout: provider
modified: '2026-11-27'
name: UseMyContext.ai
nav: Providers
network: true
overview: 'UseMyContext.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  UseMyContext.ai''s developer surface includes CLI, getting-started guide, documentation, pricing, engineering blog, support, and 10 more developer resources.'
plans:
- name: UseMyContext.ai Plans Pricing
  plan_count: 3
  slug: usemycontext-ai-plans-pricing
random_paper: 23
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 22.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.26
  coverage:
    artifact_dirs: 11
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 46.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: UseMyContext.ai Domain Security
  slug: usemycontext-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: usemycontext-ai
tags:
- Company
website: https://usemycontext.ai/
---
