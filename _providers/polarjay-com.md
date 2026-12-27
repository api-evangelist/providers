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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read-only facts about PolarJay, an official DigitalOcean partner.
  name: PolarJay Facts API
  slug: polarjay-facts-api
- baseURL: https://polarjay.com
  baseurl_source: declared
  description: Read-only facts about PolarJay, an official DigitalOcean partner. Every fact here is also on the website. The same facts are served over the Model Context Protocol at https://polarjay.com/api/mcp.
  name: PolarJay facts API API
  slug: polarjay-facts-api-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/polarjay-com/plans/polarjay-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/polarjay-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/polarjay-com/rules/polarjay-com-rules.yml
  title: ''
  type: Spectral
  url: rules/polarjay-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/polarjay-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/polarjay-com/errors/polarjay-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/polarjay-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/polarjay-com/conformance/polarjay-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/polarjay-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/polarjay-com/llms/polarjay-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/polarjay-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/polarjay-com/mcp/polarjay-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/polarjay-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/polarjay-com/hosts/polarjay-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/polarjay-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/polarjay-com/vendors/polarjay-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/polarjay-com-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://polarjay.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/polarjay-com/security/polarjay-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/polarjay-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://polarjay.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://polarjay.com/en/
- group: docs
  title: ''
  type: Documentation
  url: https://polarjay.com/en/how-it-works
- group: commercial
  title: ''
  type: Pricing
  url: https://polarjay.com/en/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://polarjay.com/en/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://polarjay.com/en/legal/privacy
created: '2026-11-21'
description: PolarJay provides AI visibility (GEO) tools that monitor how AI assistants mention and describe companies. By scanning AI responses, it alerts businesses when they are misrepresented or omitted, offering fixes to improve brand presence across AI platforms. The service includes free trials, multiple pricing tiers, and integrations with major AI providers like OpenAI, Google, and Anthropic.
image: https://polarjay.com/og/home.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at polarjay.com.
  name: PolarJay MCP Server
  slug: polarjay-com-mcp-yml
modified: '2026-11-21'
name: PolarJay
nav: Providers
network: true
overview: 'PolarJay publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including facts API API, and 1 more. Tagged areas include Company, Artificial Intelligence, Visibility, Branding, and Analytics.


  The PolarJay catalog on APIs.io includes 1 Spectral governance ruleset.


  PolarJay''s developer surface includes API reference, documentation, pricing, and 14 more developer resources.'
plans:
- name: PolarJay Plans Pricing
  plan_count: 3
  slug: polarjay-com-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: PolarJay API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: polarjay-com-rules
score:
  band: thin
  composite: 34.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 15.1
      score: 15.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.39
  coverage:
    artifact_dirs: 15
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 31.8
    contract_quality: 28.6
    developer_ergonomics: 31.9
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.4
  provenance:
    conformance: first-party
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: PolarJay Domain Security
  slug: polarjay-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: polarjay-com
tags:
- Company
- Artificial Intelligence
- Visibility
- Branding
- Analytics
website: https://polarjay.com/
---
