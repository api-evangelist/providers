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
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read‑only public feeds for Get2Great's magazine corpus and management‑tool catalog.
  name: Get2Great Public API
  slug: get2great-public-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/get2great-com/plans/get2great-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/get2great-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/get2great-com/vocabulary/get2great-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/get2great-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/get2great-com/conformance/get2great-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/get2great-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/get2great-com/llms/get2great-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/get2great-com-llms.txt
- group: build
  href: https://artifacts.apis.io/get2great-com/mcp/get2great-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/get2great-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/get2great-com/mcp/get2great-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/get2great-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/get2great-com/hosts/get2great-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/get2great-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/get2great-com/vendors/get2great-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/get2great-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://get2great.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://get2great.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://get2great.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/people-analyst
- group: docs
  title: ''
  type: Documentation
  url: https://get2great.com/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://get2great.com/tools/onboarding-plan
- group: docs
  title: ''
  type: APIReference
  url: https://get2great.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/get2great-com/security/get2great-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/get2great-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://get2great.com/
created: '2026-11-09'
description: Get2Great provides a composition-adjusted benchmarking service that offers an evidence layer behind each score, allowing users to benchmark numbers against composition‑matched references and inspect the underlying data. The platform delivers tools, reference data, and free offers to help organizations understand voluntary turnover and other metrics without requiring personal data.
image: https://get2great.com/opengraph-image?bebf030b035f31ae
layout: provider
mcp_servers:
- description: Remote MCP server at get2great.com.
  name: Get2Great MCP Server
  slug: get2great-com-mcp-yml
modified: '2026-11-09'
name: Get2Great
nav: Providers
network: true
overview: 'Get2Great is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Benchmarking, Management, Analytics, and Human Resources.


  Get2Great''s developer surface includes support, pricing, documentation, getting-started guide, API reference, and 12 more developer resources.'
plans:
- name: Get2Great Plans Pricing
  plan_count: 1
  slug: get2great-com-plans-pricing
random_paper: 25
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.52
      facet: regulatory
      mean: 18.8
      score: 8.7
      weight: 0.15
    base: 18.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.67
  coverage:
    artifact_dirs: 12
    catalog_earned: 46.3
    catalog_earned_first_party: 8.0
    catalog_gap: 68.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 8.3
    contract_quality: 0.0
    developer_ergonomics: 19.8
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 16.7
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/get2great-com/get2great-com-2026-12-08T211928.png
security:
- kind: domain-security
  name: Get2Great Domain Security
  slug: get2great-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: get2great-com
tags:
- Company
- Benchmarking
- Management
- Analytics
- Human Resources
- Software-as-a-Service
website: https://get2great.com/
---
