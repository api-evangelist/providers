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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-20'
api_count: 1
apis:
- description: API for Fastero's MCP platform as described on the product page.
  name: Fastero MCP API
  slug: fastero-mcp-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/fastero-com/plans/fastero-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fastero-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/fastero-com/llms/fastero-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fastero-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/fastero-com/well-known/fastero-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fastero-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/fastero-com/hosts/fastero-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fastero-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fastero-com/vendors/fastero-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fastero-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fastero.com/legal/terms-of-service
- group: start
  title: ''
  type: SignUp
  url: https://app.fastero.com/signup?fresh=1
- group: auth
  title: ''
  type: Security
  url: https://fastero.com/platform/govern-operate/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fastero.com/legal/privacy-policy
- group: auth
  href: https://artifacts.apis.io/fastero-com/security/fastero-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fastero-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fastero.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://fastero.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://fastero.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://fastero.com/product/mcp-server
coverage:
  checked: '2026-11-08'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec discovered on any host.
  evidence:
  - status: 404
    url: https://api.fastero.com/openapi.json
  - status: 404
    url: https://api.fastero.com/openapi.yaml
  - status: 404
    url: https://api.fastero.com/swagger.json
  - status: 404
    url: https://api.fastero.com/v1/openapi.json
  - status: 404
    url: https://api.fastero.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: Fastero is an AI and data platform where people and AI agents collaborate on a team's data. It offers tools like Claude Code, MCP, NL2SQL, and AI Studio to query databases, build dashboards, notebooks, and Streamlit apps, all behind a unified login. The platform enables agents to work with live data, providing a seamless interface for data-driven teams.
image: https://fastero.com/opengraph-image.png?62a3540456156b02
layout: provider
modified: '2026-11-08'
name: Fastero
nav: Providers
network: true
overview: 'Fastero is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Data Platform, Agents, and Dashboards.


  Fastero''s developer surface includes signup flow, pricing, engineering blog, documentation, and 10 more developer resources.'
plans:
- name: Fastero Plans Pricing
  plan_count: 2
  slug: fastero-com-plans-pricing
random_paper: 0
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.48
      facet: regulatory
      mean: 15.1
      score: 18.3
      weight: 0.15
    base: 18.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.99
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 9.5
  previous_composite: 19.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.3
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Fastero Domain Security
  slug: fastero-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fastero-com
tags:
- Company
- Artificial Intelligence
- Data Platform
- Agents
- Dashboards
- Streamlit
website: https://fastero.com/
---
