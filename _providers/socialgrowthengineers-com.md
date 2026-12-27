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
    consent_identity: false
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/socialgrowthengineers-com/llms/socialgrowthengineers-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/socialgrowthengineers-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/socialgrowthengineers-com/mcp/socialgrowthengineers-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/socialgrowthengineers-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/socialgrowthengineers-com/well-known/socialgrowthengineers-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/socialgrowthengineers-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/socialgrowthengineers-com/hosts/socialgrowthengineers-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/socialgrowthengineers-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/socialgrowthengineers-com/vendors/socialgrowthengineers-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/socialgrowthengineers-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.socialgrowthengineers.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.socialgrowthengineers.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/socialgrowthengineers-com/security/socialgrowthengineers-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/socialgrowthengineers-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://socialgrowthengineers.com/
coverage:
  checked: '2026-11-25'
  detail: The provider offers a media platform with no public API surface; attempts to fetch OpenAPI spec at the API host returned no response.
  evidence:
  - status: failed
    url: https://api.socialgrowthengineers.com/
  reason: not-a-software-company
  state: none
created: '2026-11-24'
description: Social Growth Engineers is a media platform focused on organic marketing and social growth, curating viral trends, formats, and case studies for creators and marketers. The site offers a rich collection of articles, trend analyses, and resources covering strategy, format, trend, and newcomer categories, serving over 30,000 marketers and providing insights into viral content dynamics.
image: https://www.socialgrowthengineers.com/metas/pages/meta.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.socialgrowthengineers.com.
  name: Social Growth Engineers MCP Server
  slug: socialgrowthengineers-com-mcp-yml
modified: '2026-11-24'
name: Social Growth Engineers
nav: Providers
network: true
overview: Social Growth Engineers is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Media, Marketing, Social Growth, Viral Trends, and Content Creation.
random_paper: 26
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 9.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.57
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.6
  provenance:
    mcp: first-party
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
  name: Social Growth Engineers Domain Security
  slug: socialgrowthengineers-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: socialgrowthengineers-com
tags:
- Media
- Marketing
- Social Growth
- Viral Trends
- Content Creation
website: https://socialgrowthengineers.com/
---
