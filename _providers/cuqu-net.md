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
  band: agent-ready
  dimensions:
    agent_card: flavored
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: CUQU Agentic Access
  operation_count: 1
  slug: cuqu-net-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Bearer-key (cq-sk-*) MCP JSON-RPC gateway at agent.cuqu.net/mcp that lets AI agents act on a CUQU user's behalf (register_event, check_in, create_activity and related tools), per the open-platform spe
  name: CUQU Agent MCP Gateway
  slug: cuqu-agent-mcp-gateway
- baseURL: https://cuqu.net
  baseurl_source: declared
  conformant_ops: 0
  description: 活动查询
  name: CUQU Activities API
  slug: cuqu-net-activities-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/cuqu-net/agentic-access/cuqu-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cuqu-net-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/cuqu-net/rules/cuqu-net-rules.yml
  title: ''
  type: Spectral
  url: rules/cuqu-net-rules.yml
- group: design
  href: https://artifacts.apis.io/cuqu-net/json-ld/cuqu-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cuqu-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/cuqu-net/vocabulary/cuqu-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cuqu-net-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cuqu-net/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cuqu-net/data-model/cuqu-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cuqu-net-data-model.yml
- group: design
  href: https://artifacts.apis.io/cuqu-net/conventions/cuqu-net-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cuqu-net-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cuqu-net/authentication/cuqu-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cuqu-net-authentication.yml
- group: design
  href: https://artifacts.apis.io/cuqu-net/conformance/cuqu-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cuqu-net-conformance.yml
- group: other
  href: https://artifacts.apis.io/cuqu-net/overlays/cuqu-net-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cuqu-net-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cuqu-net/llms/cuqu-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cuqu-net-llms.txt
- group: other
  href: https://artifacts.apis.io/cuqu-net/a2a/cuqu-net-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/cuqu-net-a2a.yml
- group: build
  href: https://artifacts.apis.io/cuqu-net/mcp/cuqu-net-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cuqu-net-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cuqu-net/mcp/cuqu-net-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cuqu-net-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cuqu-net/well-known/cuqu-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cuqu-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/cuqu-net/hosts/cuqu-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cuqu-net-hosts.yml
- group: build
  href: https://artifacts.apis.io/cuqu-net/integrations/cuqu-net-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cuqu-net-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cuqu-net/vendors/cuqu-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cuqu-net-vendors.yml
- group: build
  href: https://artifacts.apis.io/cuqu-net/packages/cuqu-net-packages.yml
  title: ''
  type: SDKs
  url: packages/cuqu-net-packages.yml
- group: build
  href: https://artifacts.apis.io/cuqu-net/packages/cuqu-net-packages.yml
  title: ''
  type: Packages
  url: packages/cuqu-net-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://cuqu.net/compare/signup-vs-groupchat/
- group: company
  title: ''
  type: Website
  url: https://cuqu.net/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://agent.cuqu.net/
- group: docs
  title: ''
  type: Documentation
  url: https://cuqu.net/ai-agent/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cuqu-net
- group: operate
  title: ''
  type: Support
  url: https://cuqu.net/faq/
- group: auth
  href: https://artifacts.apis.io/cuqu-net/security/cuqu-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cuqu-net-domain-security.yml
created: '2026-11-04'
description: CUQU (粗趣, now branded CUQU找搭子) is a Shenzhen-based offline interest-based social platform for young people, delivered as a WeChat mini program and operated by 光天科技（深圳）有限公司 (Guangtian Technology (Shenzhen) Co., Ltd.). Users discover and sign up for in-person group activities such as board games, ultimate frisbee, hiking, badminton and anime meetups across 100+ interest categories in 10+ cities including Shenzhen, Guangzhou, Shanghai, Beijing, Hong Kong, Macao and Singapore. CUQU also runs an open platform (agent.cuqu.net) that issues personal API keys and an MCP gateway so AI agents can query activities and register on a user's behalf, plus an open-source agent skill on GitHub.
examples:
- key_count: 23
  name: CUQU Irl Activity Full
  slug: cuqu-net-irl-activity-full
- key_count: 7
  name: CUQU Irl Activity Minimal
  slug: cuqu-net-irl-activity-minimal
- key_count: 5
  name: CUQU Irl Listing
  slug: cuqu-net-irl-listing
image: https://cuqu.net/assets/og-image.jpg
json_schemas:
- name: IRL Activity Schema v0.1
  property_count: 23
  slug: cuqu-net-irl-activity
jsonld:
- class_count: 2
  name: Cuqu Net Context
  property_count: 22
  slug: cuqu-net-context
layout: provider
mcp_servers:
- description: Official CUQU (CUQU找搭子 / 粗趣) MCP server giving AI agents live access to offline interest-group activities. Hosted Streamable HTTP gateway at agent.cuqu.net/mcp (Bearer personal cq-sk- key for write to
  name: CUQU MCP Server
  slug: cuqu-mcp-server
modified: '2026-11-04'
name: CUQU
nav: Providers
network: true
overview: 'CUQU publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Activities API, and 1 more. Tagged areas include Company, Social, Event, Activities, and Community.


  The CUQU catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CUQU''s developer surface includes authentication, signup flow, documentation, support, and 23 more developer resources.'
plans:
- name: CUQU Plans Pricing
  plan_count: 0
  slug: cuqu-net-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: CUQU Rate Limits
  slug: cuqu-net-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: CUQU API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: cuqu-net-rules
score:
  band: thin
  composite: 35.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 36.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.84
  coverage:
    artifact_dirs: 28
    catalog_earned: 56.2
    catalog_earned_first_party: 0.0
    catalog_gap: 58.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 59.9
    developer_ergonomics: 43.6
    discoverability: 75.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: CUQU Authentication
  slug: cuqu-net-authentication
  summary_line: none/http · 2 schemes
- kind: domain-security
  name: CUQU Domain Security
  slug: cuqu-net-domain-security
  summary_line: TLSv1.3
skill_count: 2
skills:
- name: cuqu-find-activities
  slug: cuqu-net-find-activities
  url: https://artifacts.apis.io/cuqu-net/skills/cuqu-net-find-activities.md
- name: cuqu
  slug: cuqu-net-provider-skill-SKILL
  url: https://artifacts.apis.io/cuqu-net/skills/cuqu-net-provider-skill-SKILL.md
slug: cuqu-net
tags:
- Company
- Social
- Event
- Activities
- Community
- Consumer
- MCP
- AI Agents
- China
- WeChat Mini Program
website: https://cuqu.net/
---
