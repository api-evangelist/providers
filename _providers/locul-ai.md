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
- description: Locul provides a developer API documented at the help center. No machine‑readable contract was found.
  name: Locul API
  slug: locul-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/locul-ai/plans/locul-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/locul-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/locul-ai/llms/locul-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/locul-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/locul-ai/well-known/locul-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/locul-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/locul-ai/well-known/locul-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/locul-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/locul-ai/hosts/locul-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/locul-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/locul-ai/vendors/locul-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/locul-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://locul.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://help.locul.ai/
- group: auth
  title: ''
  type: Security
  url: https://locul.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://locul.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://locul.ai/pricing/
- group: operate
  title: ''
  type: ChangeLog
  url: https://locul.ai/release-notes/
- group: company
  title: ''
  type: Blog
  url: https://locul.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://help.locul.ai/collections/getting-started
- group: auth
  href: https://artifacts.apis.io/locul-ai/security/locul-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/locul-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/locul-ai/security/locul-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/locul-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://locul.ai/
coverage:
  checked: '2026-11-17'
  detail: No OpenAPI, AsyncAPI, GraphQL, or gRPC spec was discoverable on the API host or docs.
  evidence:
  - status: 404
    url: https://api.locul.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: Locul is a free desktop application for AI bots that operate on a schedule, available for Mac and Windows. It transforms Claude Code or Codex plans into a team of AI bots running locally, supports local models, and can be self‑hosted by companies to sell bot services. The platform emphasizes privacy, local execution, and flexible deployment for developers and enterprises.
image: https://locul.ai/og/locul-2026-10.png
layout: provider
modified: '2026-11-17'
name: Locul
nav: Providers
network: true
overview: 'Locul is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Desktop App, Automation, Productivity, and Free Software.


  Locul''s developer surface includes support, pricing, changelog, engineering blog, getting-started guide, and 12 more developer resources.'
plans:
- name: Locul Plans Pricing
  plan_count: 3
  slug: locul-ai-plans-pricing
random_paper: 30
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.48
      facet: regulatory
      mean: 15.1
      score: 18.3
      weight: 0.15
    base: 24.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.01
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/locul-ai/locul-ai-2026-12-08T225141.png
security:
- kind: domain-security
  name: Locul Domain Security
  slug: locul-ai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Locul Vulnerability Disclosure
  slug: locul-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: locul-ai
tags:
- Artificial Intelligence
- Desktop App
- Automation
- Productivity
- Free Software
website: https://locul.ai/
---
