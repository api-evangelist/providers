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
- description: Pushwing API enables content creators to manage YouTube and Instagram publishing via AI models. Documentation is available at the linked page.
  name: Pushwing API
  slug: pushwing-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/pushwing-com/llms/pushwing-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pushwing-com-llms.txt
- group: other
  href: https://artifacts.apis.io/pushwing-com/hosts/pushwing-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pushwing-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pushwing.com/terms
- group: operate
  title: ''
  type: Support
  url: https://pushwing.com/support
- group: auth
  title: ''
  type: Security
  url: https://pushwing.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pushwing.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://pushwing.com/media/pushwing-how-it-works.mp4
- group: auth
  href: https://artifacts.apis.io/pushwing-com/security/pushwing-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pushwing-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pushwing.com/
- group: docs
  title: ''
  type: Documentation
  url: https://app.pushwing.com/docs.html
coverage:
  checked: '2026-11-22'
  detail: The provider's documentation page does not publish any OpenAPI, GraphQL, AsyncAPI, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://app.pushwing.com/docs.html
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: Pushwing provides a hosted MCP server that enables AI models like Claude, ChatGPT, and Cursor to upload, schedule, and manage YouTube videos and Instagram posts on users' own channels. The platform offers OAuth integration, early‑access free tier, and a web dashboard for content creators to control publishing across platforms, all via a public API.
image: https://pushwing.com/og/home.png
layout: provider
modified: '2026-11-22'
name: Pushwing
nav: Providers
network: true
overview: 'Pushwing is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Media, Automation, and Content.


  Pushwing''s developer surface includes support, documentation, and 8 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 14.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.9
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pushwing Domain Security
  slug: pushwing-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pushwing-com
tags:
- Company
- Artificial Intelligence
- Media
- Automation
- Content
website: https://pushwing.com/
---
