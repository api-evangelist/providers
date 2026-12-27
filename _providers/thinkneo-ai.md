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
- description: AI governance control plane API documented at the developer portal.
  name: ThinkNEO API
  slug: thinkneo-api
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://thinkneo.ai/security
- group: agent
  href: https://artifacts.apis.io/thinkneo-ai/llms/thinkneo-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thinkneo-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/thinkneo-ai/hosts/thinkneo-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thinkneo-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/thinkneo-ai/packages/thinkneo-ai-packages.yml
  title: ''
  type: Packages
  url: packages/thinkneo-ai-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://thinkneo.ai/status
- group: auth
  title: ''
  type: Security
  url: https://thinkneo.ai/security
- group: start
  title: ''
  type: Sandbox
  url: https://thinkneo.ai/playground
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@thinkneo_ai/sdk
- group: auth
  href: https://artifacts.apis.io/thinkneo-ai/security/thinkneo-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/thinkneo-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/thinkneo-ai/security/thinkneo-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/thinkneo-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/thinkneo-ai/security/thinkneo-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thinkneo-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thinkneo.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://thinkneo.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://thinkneo.ai/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://thinkneo.ai/quick-start
- group: company
  title: ''
  type: Blog
  url: https://thinkneo.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thinkneo.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thinkneo.ai/privacy-policy
coverage:
  checked: '2026-11-26'
  detail: Developer portal provides HTML docs but no OpenAPI, AsyncAPI, GraphQL, or gRPC specifications were found.
  evidence:
  - status: 200
    url: https://thinkneo.ai/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: ThinkNEO provides an AI governance control plane for mid-sized enterprises, offering runtime enforcement, policy‑driven request routing, observability, compliance readiness, and FinOps capabilities. It enables organizations to centralize AI model usage, enforce budgets, audit calls, and meet regulations such as the EU AI Act, while supporting BYOK and multi‑provider integrations.
image: https://thinkneo.ai/images/ai-governance-hero.jpg
layout: provider
modified: '2026-11-26'
name: ThinkNEO
nav: Providers
network: true
overview: 'ThinkNEO is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Governance, Enterprise, FinOps, and Compliance.


  ThinkNEO''s developer surface includes sandbox, documentation, getting-started guide, engineering blog, and 14 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 25.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    base: 24.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.91
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 64.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ThinkNEO Domain Security
  slug: thinkneo-ai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: ThinkNEO Vulnerability Disclosure
  slug: thinkneo-ai-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: ThinkNEO Trust Center
  slug: thinkneo-ai-trust-center
  summary_line: ISO 27001
slug: thinkneo-ai
tags:
- Artificial Intelligence
- Governance
- Enterprise
- FinOps
- Compliance
website: https://thinkneo.ai/
---
