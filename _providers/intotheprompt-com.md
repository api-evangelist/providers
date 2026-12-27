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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/intotheprompt-com/llms/intotheprompt-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/intotheprompt-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/intotheprompt-com/mcp/intotheprompt-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/intotheprompt-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/intotheprompt-com/hosts/intotheprompt-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/intotheprompt-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/intotheprompt-com/vendors/intotheprompt-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/intotheprompt-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://intotheprompt.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://intotheprompt.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/intotheprompt-com/security/intotheprompt-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intotheprompt-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://intotheprompt.com/
coverage:
  checked: '2026-11-12'
  detail: The provider's website offers documentation but no machine‑readable OpenAPI, GraphQL, or AsyncAPI spec.
  evidence:
  - status: 200
    url: https://intotheprompt.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: Into The Prompt provides short, practical AI learning videos for non‑technical people. It offers a library of series covering tools like ChatGPT, Claude, Prompt Engineering, and ethical AI use. Users can subscribe to monthly or quarterly plans to access all content, with a focus on hands‑on, real‑world applications. The service is built in Sri Lanka and aims to cut through AI noise for everyday learners.
layout: provider
mcp_servers:
- description: Remote MCP server at intotheprompt.com.
  name: Into The Prompt MCP Server
  slug: intotheprompt-com-mcp-yml
modified: '2026-11-12'
name: Into The Prompt
nav: Providers
network: true
overview: Into The Prompt is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Education, Video, Learning, and Non-technical.
random_paper: 1
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 18.4
      score: 9.0
      weight: 0.15
    base: 8.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.49
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/intotheprompt-com/intotheprompt-com-2026-12-08T221016.png
security:
- kind: domain-security
  name: Into The Prompt Domain Security
  slug: intotheprompt-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: intotheprompt-com
tags:
- Artificial Intelligence
- Education
- Video
- Learning
- Non-technical
website: https://intotheprompt.com/
---
