---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: CharitySense Agentic Access
  operation_count: 21
  slug: charitysense-com-agentic-access
  summary_line: 21 operations · 3 acting
api_count: 2
apis:
- baseURL: https://data.charitysense.com
  baseurl_source: declared
  conformant_ops: 1
  description: Service health and published dataset statistics. Statistics and top lists consume the Advanced allowance.
  name: CharitySense Dataset API
  slug: charitysense-com-dataset-api
- baseURL: https://data.charitysense.com
  baseurl_source: declared
  description: Identity search and related-organization discovery.
  name: CharitySense Discovery API
  slug: charitysense-com-discovery-api
- baseURL: https://data.charitysense.com
  baseurl_source: declared
  description: Canonical overlay profile and filing resources.
  name: CharitySense Profiles API
  slug: charitysense-com-profiles-api
- baseURL: https://data.charitysense.com
  baseurl_source: declared
  description: Authenticated token allowance and UTC-day usage.
  name: CharitySense Usage API
  slug: charitysense-com-usage-api
- baseURL: https://data.charitysense.com
  baseurl_source: declared
  description: Paid Advanced operations. Each request consumes the token's daily Advanced allowance.
  name: CharitySense Assistant API
  slug: charitysense-com-assistant-api
artifact_total: 38
common:
- group: commercial
  href: https://artifacts.apis.io/charitysense-com/finops/charitysense-com-finops.yml
  title: ''
  type: FinOps
  url: finops/charitysense-com-finops.yml
- group: design
  href: https://artifacts.apis.io/charitysense-com/rules/charitysense-com-rules.yml
  title: ''
  type: Spectral
  url: rules/charitysense-com-rules.yml
- group: design
  href: https://artifacts.apis.io/charitysense-com/json-ld/charitysense-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/charitysense-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/charitysense-com/vocabulary/charitysense-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/charitysense-com-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/charitysense-com/mcp/charitysense-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/charitysense-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/charitysense-com/mcp/charitysense-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/charitysense-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/charitysense-com/hosts/charitysense-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/charitysense-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/charitysense-com/integrations/charitysense-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/charitysense-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/charitysense-com/vendors/charitysense-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/charitysense-com-vendors.yml
- group: other
  href: https://artifacts.apis.io/charitysense-com/capabilities/charitysense-com-capability-edges.yml
  title: CharitySense Business Capability Map
  type: CapabilityMap
  url: capabilities/charitysense-com-capability-edges.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://data.charitysense.com/INSTRUCTIONS_FOR_AGENTS.md
- group: agent
  href: https://artifacts.apis.io/charitysense-com/agentic-access/charitysense-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/charitysense-com-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/charitysense-com/security/charitysense-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/charitysense-com-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/charitysense-com/authentication/charitysense-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/charitysense-com-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://charitysense.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://data.charitysense.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://data.charitysense.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://data.charitysense.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://data.charitysense.com/agents
- group: operate
  title: ''
  type: Support
  url: https://data.charitysense.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://data.charitysense.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://charitysense.com/insights
- group: other
  href: https://artifacts.apis.io/charitysense-com/a2a/charitysense-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/charitysense-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/charitysense-com/well-known/charitysense-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/charitysense-com-well-known.yml
- group: other
  title: ''
  type: APICatalog
  url: https://data.charitysense.com/.well-known/api-catalog
- group: build
  title: ''
  type: OpenAIPluginManifest
  url: https://data.charitysense.com/.well-known/ai-plugin.json
- group: agent
  href: https://artifacts.apis.io/charitysense-com/llms/charitysense-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/charitysense-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/charitysense-com/llms/charitysense-com-website-llms.txt
  title: llms.txt (charitysense.com website)
  type: LLMsTxt
  url: llms/charitysense-com-website-llms.txt
- group: other
  href: https://artifacts.apis.io/charitysense-com/skills/charitysense-com-instructions-for-agents.md
  title: INSTRUCTIONS_FOR_AGENTS.md (verbatim)
  type: AgentInstructions
  url: skills/charitysense-com-instructions-for-agents.md
- group: agent
  href: https://artifacts.apis.io/charitysense-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/charitysense-com/conformance/charitysense-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/charitysense-com-conformance.yml
- group: design
  href: https://artifacts.apis.io/charitysense-com/errors/charitysense-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/charitysense-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/charitysense-com/lifecycle/charitysense-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/charitysense-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/charitysense-com/conventions/charitysense-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/charitysense-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/charitysense-com/data-model/charitysense-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/charitysense-com-data-model.yml
- group: other
  href: https://artifacts.apis.io/charitysense-com/overlays/charitysense-com-data-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/charitysense-com-data-api-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/charitysense-com/plans/charitysense-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/charitysense-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/charitysense-com/rate-limits/charitysense-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/charitysense-com-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/charitysense-com/privacy/charitysense-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/charitysense-com-privacy-policy.yml
created: '2026-09-19'
description: 'CharitySense is a product of Osci Labs LLC (US) with two public surfaces. charitysense.com is an edge-AI verification platform that plugs into cameras already installed at funded hospitals, schools, water wells and orphanages, processes video on-device, and gives donors, foundations, NGOs and governments live dashboards proving a funded project is actually running. data.charitysense.com is CharitySense Data, an agent-ready nonprofit due-diligence API over public IRS Form 990 filings for U.S. nonprofits: charity search, bounded profile pages with lazily fetched sections, filing history, money-network and grant-flow evidence, related-organization discovery, durable AI research jobs, dataset statistics and a paid assistant, described by an OpenAPI 3.1.0 contract at https://data.charitysense.com/openapi.yaml. It also runs an official hosted MCP server (Streamable HTTP) at https://data.charitysense.com/mcp, listed in the official MCP Registry as io.github.oscilabs/charitysense,
  and serves an RFC 9727 API catalog, an A2A agent card, mcp.json and llms.txt.'
finops:
- has_sources: true
  method: derived
  name: CharitySense Finops
  primary_unit: ''
  service_category: ''
  slug: charitysense-com-finops
  template: true
image: https://data.charitysense.com/logo.svg
json_schemas:
- name: AgentFeedbackRequest
  property_count: 6
  slug: charitysense-com-agent-feedback-request
- name: AssistantCapabilities
  property_count: 3
  slug: charitysense-com-assistant-capabilities
- name: AssistantChatRequest
  property_count: 3
  slug: charitysense-com-assistant-chat-request
- name: AwardList
  property_count: 5
  slug: charitysense-com-award-list
- name: CharityPage
  property_count: 7
  slug: charitysense-com-charity-page
- name: CharityQuestionRequest
  property_count: 3
  slug: charitysense-com-charity-question-request
- name: CharitySection
  property_count: 5
  slug: charitysense-com-charity-section
- name: CohortFunderList
  property_count: 5
  slug: charitysense-com-cohort-funder-list
- name: DiligenceSummary
  property_count: 1
  slug: charitysense-com-diligence-summary
- name: DiscoveryResults
  property_count: 4
  slug: charitysense-com-discovery-results
- name: FeedbackResult
  property_count: 3
  slug: charitysense-com-feedback-result
- name: FunderList
  property_count: 5
  slug: charitysense-com-funder-list
- name: GranteeList
  property_count: 5
  slug: charitysense-com-grantee-list
- name: Health
  property_count: 4
  slug: charitysense-com-health
- name: QuestionResult
  property_count: 3
  slug: charitysense-com-question-result
- name: SearchResults
  property_count: 9
  slug: charitysense-com-search-results
- name: Stats
  property_count: 10
  slug: charitysense-com-stats
- name: SubawardList
  property_count: 6
  slug: charitysense-com-subaward-list
- name: TopLists
  property_count: 3
  slug: charitysense-com-top-lists
- name: UsageSummary
  property_count: 5
  slug: charitysense-com-usage-summary
jsonld:
- class_count: 37
  name: Charitysense Com Context
  property_count: 135
  slug: charitysense-com-context
layout: provider
mcp_servers:
- description: Official hosted MCP server (Streamable HTTP) at https://data.charitysense.com/mcp, published in the official MCP Registry as io.github.oscilabs/charitysense 1.0.0 (status active, published 2026-11-23)
  name: CharitySense Research MCP Server
  slug: charitysense-research
modified: '2026-12-05'
name: CharitySense
nav: Providers
network: true
overview: 'CharitySense publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Dataset API, Discovery API, Profiles API, and 2 more. Tagged areas include Non-Profit, Charities, Due Diligence, IRS Form 990, and Donor Research.


  The CharitySense catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CharitySense''s developer surface includes pricing, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 32 more developer resources.'
plans:
- name: CharitySense Plans Pricing
  plan_count: 1
  slug: charitysense-com-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 2
  name: CharitySense Rate Limits
  slug: charitysense-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: CharitySense API Rules
  rule_count: 61
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 8
  slug: charitysense-com-rules
score:
  band: developing
  composite: 52.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.25
      facet: regulatory
      mean: 13.3
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.75
  coverage:
    artifact_dirs: 39
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 35.6
    contract_quality: 75.1
    developer_ergonomics: 57.6
    discoverability: 85.0
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 52.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/charitysense-com/charitysense-com-2026-10-11T102848.png
security:
- kind: authentication
  name: CharitySense Authentication
  slug: charitysense-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: CharitySense Domain Security
  slug: charitysense-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: charitysense-com-instructions-for-agents
  slug: charitysense-com-instructions-for-agents
  url: https://artifacts.apis.io/charitysense-com/skills/charitysense-com-instructions-for-agents.md
- name: report-a-data-gap-or-result-problem-back-to-charitysense
  slug: charitysense-com-report-a-data-gap
  url: https://artifacts.apis.io/charitysense-com/skills/charitysense-com-report-a-data-gap.md
- name: research-a-u-s-charity-from-a-name-or-ein
  slug: charitysense-com-research-a-charity
  url: https://artifacts.apis.io/charitysense-com/skills/charitysense-com-research-a-charity.md
- name: trace-grant-flows-and-funders-for-a-charity-or-cohort
  slug: charitysense-com-trace-grant-flows
  url: https://artifacts.apis.io/charitysense-com/skills/charitysense-com-trace-grant-flows.md
slug: charitysense-com
tags:
- Non-Profit
- Charities
- Due Diligence
- IRS Form 990
- Donor Research
- Grants
- Philanthropy
- Open Data
- Agents
- A2A
- Impact Verification
- Edge AI
- United States
- Company
website: https://charitysense.com/
---
