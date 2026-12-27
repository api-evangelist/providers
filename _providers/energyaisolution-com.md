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
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    mcp_registry_listing: listed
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
  score: 6.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/energyaisolution-com/authentication/energyaisolution-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/energyaisolution-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/energyaisolution-com/llms/energyaisolution-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/energyaisolution-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/energyaisolution-com/mcp/energyaisolution-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/energyaisolution-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/energyaisolution-com/hosts/energyaisolution-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/energyaisolution-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/energyaisolution-com/security/energyaisolution-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/energyaisolution-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://energyaisolution.com/
- group: docs
  title: ''
  type: Documentation
  url: https://energyaisolution.com/guides
- group: docs
  title: ''
  type: APIReference
  url: https://energyaisolution.com/agents
- group: start
  title: ''
  type: GettingStarted
  url: https://energyaisolution.com/quote-review
- group: operate
  title: ''
  type: Support
  url: https://energyaisolution.com/installer-standards
- group: commercial
  title: ''
  type: TermsOfService
  url: https://energyaisolution.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://energyaisolution.com/privacy
- group: commercial
  href: https://artifacts.apis.io/energyaisolution-com/terms/energyaisolution-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/energyaisolution-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/energyaisolution-com/privacy/energyaisolution-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/energyaisolution-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/energyaisolution-com/eligibility/energyaisolution-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/energyaisolution-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/energyaisolution-com/ai-preferences/energyaisolution-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/energyaisolution-com-ai-preferences.yml
coverage:
  checked: '2026-10-30'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite accessible documentation.
  evidence:
  - status: 404
    url: https://api.energyaisolution.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-30'
description: EnergyAI provides AI‑driven decision support for residential energy choices, offering tools for solar, weatherization, EV charging, battery storage and heat pump planning. Users can obtain personalized quotes, incentive information, and evidence‑based recommendations, while agents can call the platform to retrieve estimates and compliance data. The service emphasizes transparency, human review options, and integrates with energy‑related data sources to help people and their agents make informed energy decisions.
image: https://energyaisolution.com/logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at energyaisolution.com.
  name: energyaisolution-com MCP Server
  slug: energyaisolution-com-mcp-yml
modified: '2026-10-30'
name: energyaisolution-com
nav: Providers
network: true
overview: 'energyaisolution-com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Artificial Intelligence, Decision Support, Renewable Energy, and Home Improvement.


  energyaisolution-com''s developer surface includes authentication, documentation, API reference, getting-started guide, support, and 11 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 20.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.04
      facet: regulatory
      mean: 13.2
      score: 12.9
      weight: 0.15
    base: 20.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.59
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 12.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/energyaisolution-com/energyaisolution-com-2026-11-03T131521.png
security:
- kind: authentication
  name: energyaisolution-com Authentication
  slug: energyaisolution-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: energyaisolution-com Domain Security
  slug: energyaisolution-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: energyaisolution-com
tags:
- Energy
- Artificial Intelligence
- Decision Support
- Renewable Energy
- Home Improvement
website: https://energyaisolution.com/
---
