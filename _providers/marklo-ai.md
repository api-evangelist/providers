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
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Marklo MCP Server – Documentation provides API details for the Marklo agentic marketing workspace.
  name: Marklo MCP
  slug: marklo-mcp
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/marklo-ai/vendors/marklo-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/marklo-ai-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/marklo-ai/plans/marklo-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/marklo-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/marklo-ai/llms/marklo-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/marklo-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/marklo-ai/mcp/marklo-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/marklo-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/marklo-ai/well-known/marklo-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/marklo-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/marklo-ai/hosts/marklo-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/marklo-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/marklo-ai/integrations/marklo-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/marklo-ai-integration-edges.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://marklo.ai/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://help.marklo.ai/en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://marklo.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://marklo.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.marklo.ai/sign-up
- group: start
  title: ''
  type: GettingStarted
  url: https://help.marklo.ai/en/collections/1-getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://help.marklo.ai/
- group: auth
  href: https://artifacts.apis.io/marklo-ai/security/marklo-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marklo-ai-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://marklo.ai/blog
- group: company
  title: ''
  type: Website
  url: https://marklo.ai
coverage:
  checked: '2026-12-22'
  detail: Documentation is HTML without a downloadable OpenAPI/GraphQL/AsyncAPI spec.
  evidence:
  - status: 200
    url: https://marklo.ai/docs/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: Marklo AI provides an agentic marketing workspace designed for modern retail brands. The platform offers a self‑planning marketing calendar that automatically generates and optimizes campaigns based on inventory, sales trends, and past performance. It aims to streamline content creation, schedule posts, and deliver data‑driven insights to boost brand visibility and conversion rates. Marklo AI is positioned as an AI‑powered solution for marketers seeking automated, intelligent campaign management.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/marklo-ai.png
layout: provider
mcp_servers:
- description: Remote MCP server at help.marklo.ai.
  name: Marklo AI MCP Server
  slug: marklo-ai-mcp-yml
modified: '2026-10-06'
name: Marklo AI
nav: Providers
network: true
overview: 'Marklo AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Marketing, Automation, and Retail.


  Marklo AI''s developer surface includes support, pricing, signup flow, getting-started guide, documentation, engineering blog, and 11 more developer resources.'
plans:
- name: Marklo AI Plans Pricing
  plan_count: 4
  slug: marklo-ai-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 25.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 25.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.27
  coverage:
    artifact_dirs: 12
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 22.1
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 3.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/marklo-ai/marklo-ai-2026-07-25T230241.png
security:
- kind: domain-security
  name: Marklo AI Domain Security
  slug: marklo-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: marklo-ai
tags:
- Company
- Artificial Intelligence
- Marketing
- Automation
- Retail
website: https://marklo.ai
---
