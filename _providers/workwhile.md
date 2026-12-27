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
    mcp_server: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The WorkWhile API lets businesses request workers programmatically and create workflows and automations to request, edit and update their flexible labor needs from existing scheduling, routing, HR or '
  name: WorkWhile API
  slug: workwhile-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/workwhile/llms/workwhile-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/workwhile-llms.txt
- group: other
  href: https://artifacts.apis.io/workwhile/hosts/workwhile-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/workwhile-hosts.yml
- group: build
  href: https://artifacts.apis.io/workwhile/integrations/workwhile-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/workwhile-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/workwhile/vendors/workwhile-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/workwhile-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/workwhile
- group: auth
  href: https://artifacts.apis.io/workwhile/security/workwhile-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/workwhile-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.workwhile.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.workwhile.ai/api
- group: company
  title: ''
  type: Blog
  url: https://www.workwhile.ai/blog
- group: company
  title: ''
  type: EngineeringBlog
  url: https://tech.workwhile.ai/
- group: company
  title: ''
  type: Newsroom
  url: https://www.workwhile.ai/newsroom
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.workwhile.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.workwhile.ai/workwhile-privacy-policy
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/workwhileai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/workwhilejobs/
coverage:
  checked: '2026-12-25'
  detail: WorkWhile's API page (www.workwhile.ai/api) markets programmatic shift requests but offers only a get-in-touch form, with no public reference, base URL or contract; contract probes on www, tech and api.workwhile.ai and the github.com/workwhile org (one unrelated repo) found no OpenAPI, AsyncAPI, GraphQL, MCP, gRPC or WSDL.
  evidence:
  - status: 200
    url: https://www.workwhile.ai/api
  - status: 200
    url: https://www.workwhile.ai/
  reason: sales-gate
  state: gated
created: '2026-12-25'
description: 'WorkWhile is an AI-powered flexible labor platform that matches businesses with reliable, high-quality hourly workers for warehousing and logistics, manufacturing and production, hospitality and events, facilities and food services, and retail and merchandising. Businesses request and manage shifts through the WorkWhile business app or programmatically through the WorkWhile API, which integrates staffing requests into scheduling, routing and HR systems; its Newday product lets companies manage their own workforce in real time, and workers find shifts through the WorkWhile mobile apps. The API is not publicly documented: access is arranged through a contact form on the API page.'
image: https://cdn.prod.website-files.com/67f96b9cea05d05151ff6d46/683087bb612f02a411b9e3a0_WW_logo_webclip_256x256.png
layout: provider
modified: '2026-12-25'
name: WorkWhile
nav: Providers
network: true
overview: 'WorkWhile is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Staffing, Workforce Management, Hourly Work, and Labor Marketplace.


  WorkWhile''s developer surface includes engineering blog and 14 more developer resources.'
plans:
- name: WorkWhile Plans Pricing
  plan_count: 0
  slug: workwhile-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: WorkWhile Rate Limits
  slug: workwhile-rate-limits
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 14.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.05
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: WorkWhile Domain Security
  slug: workwhile-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: workwhile
tags:
- Company
- Staffing
- Workforce Management
- Hourly Work
- Labor Marketplace
- Logistics
- Hospitality
- Artificial Intelligence
website: https://www.workwhile.ai/
---
