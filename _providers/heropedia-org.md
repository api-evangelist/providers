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
  score: 3.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/heropedia-org/mcp/heropedia-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/heropedia-org-mcp.yml
- group: other
  href: https://artifacts.apis.io/heropedia-org/hosts/heropedia-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/heropedia-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/heropedia-org/vendors/heropedia-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/heropedia-org-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.heropedia.org/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.heropedia.org/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.heropedia.org/blog
- group: auth
  href: https://artifacts.apis.io/heropedia-org/security/heropedia-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heropedia-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://heropedia.org/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://www.heropedia.org/mcp
  - status: 200
    url: https://heropedia.org/
  reason: no-developer-program
  state: none
created: '2026-11-11'
description: Heropedia provides AI‑driven office‑hour style mentorship, pairing users with historical and modern “heroes” – from Elon Musk to Steve Jobs – who ask hard questions, challenge premises, and suggest actionable next steps. The platform offers role‑specific prompts, multilingual support, and integrates with LLMs like Claude, Codex, and Antigravity to generate concise guidance. It is a product of SiliconRoshi.AI and aims to help founders, engineers, and creators accelerate learning through curated expert dialogues.
layout: provider
mcp_servers:
- description: Remote MCP server at www.heropedia.org.
  name: Heropedia MCP Server
  slug: heropedia-org-mcp-yml
modified: '2026-11-11'
name: Heropedia
nav: Providers
network: true
overview: 'Heropedia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Mentorship, Productivity, LLM, and Office Hours.


  Heropedia''s developer surface includes support, engineering blog, and 6 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 15.1
      score: 4.5
      weight: 0.15
    base: 8.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.01
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/heropedia-org/heropedia-org-2026-12-08T214447.png
security:
- kind: domain-security
  name: Heropedia Domain Security
  slug: heropedia-org-domain-security
  summary_line: TLSv1.3
slug: heropedia-org
tags:
- Artificial Intelligence
- Mentorship
- Productivity
- LLM
- Office Hours
website: https://heropedia.org/
---
