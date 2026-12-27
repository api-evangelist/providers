---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/onsa-ai/llms/onsa-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onsa-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/onsa-ai/mcp/onsa-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/onsa-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/onsa-ai/well-known/onsa-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/onsa-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/onsa-ai/hosts/onsa-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/onsa-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/onsa-ai/vendors/onsa-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/onsa-ai-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.onsa.ai/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://dev.onsa.ai/
- group: auth
  href: https://artifacts.apis.io/onsa-ai/security/onsa-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onsa-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://onsa.ai/
coverage:
  checked: '2026-11-19'
  detail: The provider's documentation site renders content via JavaScript, preventing automated retrieval of machine‑readable specifications.
  evidence:
  - status: 200
    url: https://www.onsa.ai
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-19'
description: Onsa.ai is an AI‑powered B2B sales automation platform founded in 2025. It offers five specialized AI agents that handle ideal customer profile creation, lead sourcing, qualification, personalized outreach, meeting preparation, and call analysis. Headquartered in Seattle, Washington, the service helps SaaS sales teams automate repetitive tasks, improve prospecting efficiency, and scale outbound efforts without credit‑card required free tier.
image: https://cdn.prod.website-files.com/67ac5318774ae9ae330e29ca/694d961d90cceb00e686104c_open%20graph%20main-1.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.onsa.ai.
  name: Onsa.ai MCP Server
  slug: onsa-ai-mcp-yml
modified: '2026-11-19'
name: Onsa.ai
nav: Providers
network: true
overview: 'Onsa.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Sales Automation, B2B, Software-as-a-Service, and Seattle.


  Onsa.ai''s developer surface includes documentation and 8 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 15.1
      score: 11.7
      weight: 0.15
    base: 7.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.02
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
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
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Onsa.ai Domain Security
  slug: onsa-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: onsa-ai
tags:
- Artificial Intelligence
- Sales Automation
- B2B
- Software-as-a-Service
- Seattle
website: https://onsa.ai/
---
