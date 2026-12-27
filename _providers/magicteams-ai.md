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
    agent_card: flavored
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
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
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: ''
  name: Magic Teams API
  slug: magic-teams-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/magicteams-ai/conventions/magicteams-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/magicteams-ai-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://magicteams.ai/privacy
- group: auth
  href: https://artifacts.apis.io/magicteams-ai/authentication/magicteams-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/magicteams-ai-authentication.yml
- group: agent
  href: https://artifacts.apis.io/magicteams-ai/llms/magicteams-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/magicteams-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/magicteams-ai/a2a/magicteams-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/magicteams-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/magicteams-ai/mcp/magicteams-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/magicteams-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/magicteams-ai/well-known/magicteams-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/magicteams-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/magicteams-ai/well-known/magicteams-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/magicteams-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/magicteams-ai/hosts/magicteams-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/magicteams-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/magicteams-ai/vendors/magicteams-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/magicteams-ai-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://magicteams.ai/privacy
- group: company
  title: ''
  type: Blog
  url: https://blog.magicteams.ai
- group: auth
  href: https://artifacts.apis.io/magicteams-ai/security/magicteams-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/magicteams-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/magicteams-ai/security/magicteams-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/magicteams-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://magicteams.ai/
- group: other
  href: https://artifacts.apis.io/magicteams-ai/privacy/magicteams-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/magicteams-ai-privacy-policy.yml
coverage:
  checked: '2026-10-29'
  detail: Documentation is publicly available at https://docs.magicteams.ai/ but no machine‑readable OpenAPI, AsyncAPI, GraphQL, or other spec is published.
  evidence:
  - status: 200
    url: https://docs.magicteams.ai/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: Magic Teams AI provides an AI Operating System (AIOS) for founders, delivering a daily brief, approved follow‑through, and a unified operating layer across inboxes, meetings, and files. It also offers a voice conversation platform with real‑time transcription, call management, campaign automation, and webhook events, powered by edge computing, Supabase, and Twilio integration.
image: data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Crect width='100' height='100' rx='30' fill='%23F3EFE8'/%3E%3Ccircle cx='50' cy='50' r='17' fill='%23FF6A00'/%3E%3C/svg%3E
layout: provider
mcp_servers:
- description: Remote MCP server at ai-ready.magicteams.ai.
  name: magicteams-ai MCP Server
  slug: magicteams-ai-mcp-yml
modified: '2026-10-29'
name: magicteams-ai
nav: Providers
network: true
overview: 'magicteams-ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Productivity, Automation, Voice, and Startups.


  magicteams-ai''s developer surface includes authentication, engineering blog, and 14 more developer resources.'
plans:
- name: magicteams-ai Plans Pricing
  plan_count: 0
  slug: magicteams-ai-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: magicteams-ai Rate Limits
  slug: magicteams-ai-rate-limits
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.05
      facet: regulatory
      mean: 15.1
      score: 22.1
      weight: 0.15
    base: 14.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.32
  coverage:
    artifact_dirs: 26
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 76.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.3
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/magicteams-ai/magicteams-ai-2026-11-03T135222.png
security:
- kind: authentication
  name: magicteams-ai Authentication
  slug: magicteams-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: magicteams-ai Domain Security
  slug: magicteams-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: magicteams-ai Vulnerability Disclosure
  slug: magicteams-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: magicteams-ai
tags:
- Artificial Intelligence
- Productivity
- Automation
- Voice
- Startups
website: https://magicteams.ai/
---
