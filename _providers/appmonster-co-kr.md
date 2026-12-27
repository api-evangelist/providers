---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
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
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 30
  human_in_the_loop: 0
  name: Appmonster Agentic Access
  operation_count: 33
  slug: appmonster-co-kr-agentic-access
  summary_line: 33 operations · 30 acting
api_count: 2
apis:
- baseURL: https://okagent.kr
  baseurl_source: declared
  description: The calendar API from Appmonster, for calendar.
  name: Appmonster Calendar API
  slug: appmonster-co-kr-calendar-api
- baseURL: https://okagent.kr
  baseurl_source: declared
  description: The delivery API from Appmonster, for delivery.
  name: Appmonster Delivery API
  slug: appmonster-co-kr-delivery-api
- baseURL: https://okagent.kr
  baseurl_source: declared
  description: The hwp API from Appmonster, for hwp.
  name: Appmonster Hwp API
  slug: appmonster-co-kr-hwp-api
- baseURL: https://okagent.kr
  baseurl_source: declared
  description: The japan API from Appmonster, for japan.
  name: Appmonster Japan API
  slug: appmonster-co-kr-japan-api
- baseURL: https://okagent.kr
  baseurl_source: declared
  description: The ofd API from Appmonster, for ofd.
  name: Appmonster Ofd API
  slug: appmonster-co-kr-ofd-api
- baseURL: https://okagent.kr
  baseurl_source: declared
  description: The public-data API from Appmonster, for public-data.
  name: Appmonster Public Data API
  slug: appmonster-co-kr-public-data-api
- baseURL: https://okagent.kr
  baseurl_source: declared
  description: The Requests API from Appmonster, for requests.
  name: Appmonster Requests API
  slug: appmonster-co-kr-requests-api
- baseURL: https://okagent.kr
  baseurl_source: declared
  description: The trade API from Appmonster, for trade.
  name: Appmonster Trade API
  slug: appmonster-co-kr-trade-api
- baseURL: https://okagent.kr
  baseurl_source: declared
  description: The Usage API from Appmonster, for usage.
  name: Appmonster Usage API
  slug: appmonster-co-kr-usage-api
- baseURL: https://okagent.kr
  baseurl_source: declared
  description: The world API from Appmonster, for world.
  name: Appmonster World API
  slug: appmonster-co-kr-world-api
artifact_total: 23
common:
- group: agent
  title: ''
  type: MCPServer
  url: https://okagent.kr/api/mcp
- group: agent
  href: https://artifacts.apis.io/appmonster-co-kr/agentic-access/appmonster-co-kr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/appmonster-co-kr-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/appmonster-co-kr/rate-limits/appmonster-co-kr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/appmonster-co-kr-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/appmonster-co-kr/plans/appmonster-co-kr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/appmonster-co-kr-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/appmonster-co-kr/rules/appmonster-co-kr-rules.yml
  title: ''
  type: Spectral
  url: rules/appmonster-co-kr-rules.yml
- group: design
  href: https://artifacts.apis.io/appmonster-co-kr/json-ld/appmonster-co-kr-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/appmonster-co-kr-context.jsonld
- group: design
  href: https://artifacts.apis.io/appmonster-co-kr/vocabulary/appmonster-co-kr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/appmonster-co-kr-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/appmonster-co-kr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/appmonster-co-kr/data-model/appmonster-co-kr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/appmonster-co-kr-data-model.yml
- group: design
  href: https://artifacts.apis.io/appmonster-co-kr/conventions/appmonster-co-kr-conventions.yml
  title: ''
  type: Conventions
  url: conventions/appmonster-co-kr-conventions.yml
- group: design
  href: https://artifacts.apis.io/appmonster-co-kr/errors/appmonster-co-kr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/appmonster-co-kr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/appmonster-co-kr/conformance/appmonster-co-kr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/appmonster-co-kr-conformance.yml
- group: agent
  href: https://artifacts.apis.io/appmonster-co-kr/llms/appmonster-co-kr-okagent-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/appmonster-co-kr-okagent-llms.txt
- group: agent
  href: https://artifacts.apis.io/appmonster-co-kr/llms/appmonster-co-kr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/appmonster-co-kr-llms.txt
- group: build
  href: https://artifacts.apis.io/appmonster-co-kr/mcp/appmonster-co-kr-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/appmonster-co-kr-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/appmonster-co-kr/hosts/appmonster-co-kr-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/appmonster-co-kr-hosts.yml
- group: build
  href: https://artifacts.apis.io/appmonster-co-kr/integrations/appmonster-co-kr-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/appmonster-co-kr-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/appmonster-co-kr/vendors/appmonster-co-kr-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/appmonster-co-kr-vendors.yml
- group: build
  href: https://artifacts.apis.io/appmonster-co-kr/packages/appmonster-co-kr-packages.yml
  title: ''
  type: SDKs
  url: packages/appmonster-co-kr-packages.yml
- group: build
  href: https://artifacts.apis.io/appmonster-co-kr/packages/appmonster-co-kr-packages.yml
  title: ''
  type: Packages
  url: packages/appmonster-co-kr-packages.yml
- group: auth
  href: https://artifacts.apis.io/appmonster-co-kr/authentication/appmonster-co-kr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/appmonster-co-kr-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://appmonster.co.kr/
- group: auth
  href: https://artifacts.apis.io/appmonster-co-kr/security/appmonster-co-kr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/appmonster-co-kr-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://appmonster.co.kr/guides
- group: company
  title: ''
  type: Newsroom
  url: https://appmonster.co.kr/news/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://appmonster.co.kr/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://okagent.kr/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://okagent.kr/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://appmonster.co.kr/services
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/groove79
- group: start
  title: ''
  type: SignUp
  url: https://okagent.kr/en
- group: operate
  title: ''
  type: Support
  url: https://pf.kakao.com/_SqLmX/chat
- group: company
  title: ''
  type: About
  url: https://appmonster.co.kr/about
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://okagent.kr/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://okagent.kr/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://okagent.kr/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/groove79/kmcp/blob/master/llms-install.md
created: '2026-12-24'
description: Appmonster (앱몬스터) is a Korean mobile app developer based in Incheon that offers monthly web and app maintenance, AEO automation and Firebase/web security reviews, and builds its own apps (RideTalk, RouteFinding). It also runs OK Agent (okagent.kr), a human-approval API that lets AI agents ask a person on KakaoTalk, Slack, Discord or Telegram before an irreversible action, and K-MCP, an open-source (MIT) set of MCP servers for Korean platforms such as Naver Smart Store, Coupang, Cafe24, Toss Payments, Popbill and KakaoTalk, plus a free remote MCP server and REST API for holidays, business days, tax deadlines, HWP documents, parcel tracking and landed cost. The record was harvested from the MCP Registry under the name of its Cafe24 MCP server (@appmonster/mcp-cafe24); Cafe24 itself is a separate company.
image: https://appmonster.co.kr/icons/appmonster.png
json_schemas:
- name: Request
  property_count: 12
  slug: appmonster-co-kr-request
- name: Usage
  property_count: 6
  slug: appmonster-co-kr-usage
jsonld:
- class_count: 3
  name: Appmonster Co Kr Context
  property_count: 21
  slug: appmonster-co-kr-context
layout: provider
mcp_servers:
- description: ''
  name: Appmonster MCP Server
  slug: mcp
modified: '2026-12-24'
name: Appmonster
nav: Providers
network: true
overview: 'Appmonster publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Calendar API, Delivery API, Hwp API, and 7 more. Tagged areas include Company, MCP, AI Agents, Human-in-the-loop, and Approvals.


  The Appmonster catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Appmonster''s developer surface includes authentication, documentation, pricing, signup flow, support, getting-started guide, and 31 more developer resources.'
plans:
- name: Appmonster Plans Pricing
  plan_count: 3
  slug: appmonster-co-kr-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 3
  name: Appmonster Rate Limits
  slug: appmonster-co-kr-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Appmonster API Rules
  rule_count: 57
  severity_counts:
    error: 45
    hint: 0
    info: 7
    warn: 5
  slug: appmonster-co-kr-rules
score:
  band: strong
  composite: 54.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.51
  coverage:
    artifact_dirs: 24
    catalog_earned: 80.2
    catalog_earned_first_party: 24.0
    catalog_gap: 34.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 67.4
    developer_ergonomics: 45.9
    discoverability: 76.7
    operational_transparency: 33.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Appmonster Authentication
  slug: appmonster-co-kr-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Appmonster Domain Security
  slug: appmonster-co-kr-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 3
skills:
- name: appmonster-co-kr-delivery-track-parcel
  slug: appmonster-co-kr-delivery-track-parcel
  url: https://artifacts.apis.io/appmonster-co-kr/skills/appmonster-co-kr-delivery-track-parcel.md
- name: appmonster-co-kr-human-approval-gate
  slug: appmonster-co-kr-human-approval-gate
  url: https://artifacts.apis.io/appmonster-co-kr/skills/appmonster-co-kr-human-approval-gate.md
- name: appmonster-co-kr-trade-calc-landed-cost
  slug: appmonster-co-kr-trade-calc-landed-cost
  url: https://artifacts.apis.io/appmonster-co-kr/skills/appmonster-co-kr-trade-calc-landed-cost.md
slug: appmonster-co-kr
tags:
- Company
- MCP
- AI Agents
- Human-in-the-loop
- Approvals
- South Korea
- E-Commerce
- App Development
- Holidays
- Business Days
website: https://appmonster.co.kr/
---
