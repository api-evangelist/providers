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
    well_known_catalog: true
  schema_version: '0.2'
  score: 8.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for accessing product listings and builder information as described in the Guides documentation.
  name: WhatAreYouBuilding.AI API
  slug: whatareyoubuildingai-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/whatareyoubuilding-ai/conformance/whatareyoubuilding-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/whatareyoubuilding-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/whatareyoubuilding-ai/llms/whatareyoubuilding-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/whatareyoubuilding-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/whatareyoubuilding-ai/mcp/whatareyoubuilding-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/whatareyoubuilding-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/whatareyoubuilding-ai/well-known/whatareyoubuilding-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/whatareyoubuilding-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/whatareyoubuilding-ai/hosts/whatareyoubuilding-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/whatareyoubuilding-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/whatareyoubuilding-ai/vendors/whatareyoubuilding-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/whatareyoubuilding-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://whatareyoubuilding.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://whatareyoubuilding.ai/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://whatareyoubuilding.ai/guides
- group: auth
  href: https://artifacts.apis.io/whatareyoubuilding-ai/security/whatareyoubuilding-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whatareyoubuilding-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://whatareyoubuilding.ai/
created: '2026-11-28'
description: WhatAreYouBuilding.AI is an indie builder and AI product directory that lists independent builders and their AI, SaaS, and developer tools worldwide. It provides a free, searchable catalog of products across countries and funding stages, enabling users and AI agents to discover and explore innovative offerings. The platform aims to connect creators with audiences, fostering visibility and collaboration in the AI ecosystem.
image: https://whatareyoubuilding.ai/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at whatareyoubuilding.ai.
  name: WhatAreYouBuilding.AI MCP Server
  slug: whatareyoubuilding-ai-mcp-yml
modified: '2026-11-28'
name: WhatAreYouBuilding.AI
nav: Providers
network: true
overview: 'WhatAreYouBuilding.AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Directory, Indie Builders, and Marketplace.


  WhatAreYouBuilding.AI''s developer surface includes documentation and 10 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 15.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.84
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 76.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: WhatAreYouBuilding.AI Domain Security
  slug: whatareyoubuilding-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: whatareyoubuilding-ai
tags:
- Company
- Artificial Intelligence
- Directory
- Indie Builders
- Marketplace
website: https://whatareyoubuilding.ai/
---
