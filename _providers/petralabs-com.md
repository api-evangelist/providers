---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    markdown_negotiation: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Partner REST API for the Petra Labs AI search visibility platform, letting customer teams pull visibility, citation and sentiment data into their own reporting and dashboards. The endpoint reference i
  name: Petra REST API
  slug: petra-rest-api
- description: 'MCP server that connects Claude and other AI agents directly to a customer''s Petra visibility data, so teams can ask questions about their AI search data in plain language. The connection details are '
  name: Petra MCP Server
  slug: petra-mcp-server
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/petralabs-com/plans/petralabs-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/petralabs-com-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/petralabs-com/hosts/petralabs-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/petralabs-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/petralabs-com/vendors/petralabs-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/petralabs-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/petralabs-com/security/petralabs-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/petralabs-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.petralabs.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.petralabs.com/
- group: start
  title: ''
  type: Login
  url: https://app.petralabs.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.petralabs.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.petralabs.com/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://www.petralabs.com/intelligence/petra-labs-pricing
- group: company
  title: ''
  type: Blog
  url: https://www.petralabs.com/intelligence
- group: operate
  title: ''
  type: Support
  url: https://www.petralabs.com/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/petra-labs-ai/
- group: other
  title: ''
  type: X
  url: https://x.com/petra_labs
coverage:
  checked: '2026-12-23'
  detail: docs.petralabs.com advertises an API reference and an MCP server for Petra Labs partners but renders only a Google/email sign-in form for the Petra app account, so no endpoint, base URL or tool list is publicly readable.
  evidence:
  - status: 200
    url: https://docs.petralabs.com/
  - status: 404
    url: https://docs.petralabs.com/llms.txt
  - status: 200
    url: https://www.petralabs.com/intelligence/petra-labs-self-service-ai-visibility-tracker
  reason: customer-only-docs
  state: gated
created: '2026-12-23'
description: Petra Labs, Inc. is an answer engine optimization (AEO) company that helps brands win AI search, combining a proprietary platform with an embedded services team. Its platform surfaces the queries buyers ask AI assistants, tracks brand presence, sentiment and competitive threats across major AI platforms, delivers full-stack AEO execution, and attributes AI search activity to pipeline and revenue with custom market mix models. Partners and self-service enterprise customers get a REST API and an MCP server that connect Claude and other AI agents to their Petra visibility data, documented behind a partner sign-in at docs.petralabs.com.
image: https://framerusercontent.com/images/LmftbJqhDqFdHEhuaLrKwwE84.png
layout: provider
modified: '2026-12-23'
name: Petra Labs
nav: Providers
network: true
overview: 'Petra Labs is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Search, Answer Engine Optimization, Marketing, and Analytics.


  Petra Labs'' developer surface includes documentation, pricing, engineering blog, support, and 10 more developer resources.'
plans:
- name: Petra Labs Plans Pricing
  plan_count: 1
  slug: petralabs-com-plans-pricing
random_paper: 2
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 19.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.79
  coverage:
    artifact_dirs: 7
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Petra Labs Domain Security
  slug: petralabs-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: petralabs-com
tags:
- Company
- AI Search
- Answer Engine Optimization
- Marketing
- Analytics
- Attribution
- MCP
website: https://www.petralabs.com/
---
