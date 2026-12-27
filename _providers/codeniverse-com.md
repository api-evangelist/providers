---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: open
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server (streamable HTTP at /mcp, SSE at /sse) advertised in codeniverse.com/llms.txt, letting AI clients read CODENIVERSE services, company profile, articles, FAQ and sit
  name: CODENIVERSE MCP Server
  slug: codeniverse-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/codeniverse-com/plans/codeniverse-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/codeniverse-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/codeniverse-com/authentication/codeniverse-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/codeniverse-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/codeniverse-com/llms/codeniverse-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/codeniverse-com-llms.txt
- group: build
  href: https://artifacts.apis.io/codeniverse-com/mcp/codeniverse-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/codeniverse-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/codeniverse-com/well-known/codeniverse-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/codeniverse-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/codeniverse-com/hosts/codeniverse-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/codeniverse-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/codeniverse-com/vendors/codeniverse-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/codeniverse-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/codeniverse-com/security/codeniverse-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/codeniverse-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://codeniverse.com/
- group: company
  title: ''
  type: Blog
  url: https://codeniverse.com/insights
- group: operate
  title: ''
  type: Support
  url: https://codeniverse.com/contact
- group: operate
  title: ''
  type: FAQ
  url: https://codeniverse.com/faq
- group: agent
  title: ''
  type: LLMsTxt
  url: https://codeniverse.com/llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://codeniverse.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://codeniverse.com/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/codeniverse
- group: commercial
  href: https://artifacts.apis.io/codeniverse-com/terms/codeniverse-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/codeniverse-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/codeniverse-com/privacy/codeniverse-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/codeniverse-com-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/codeniverse-com/data-license/codeniverse-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/codeniverse-com-data-license.yml
created: '2026-11-04'
description: CODENIVERSE (CODENIVERSE Co., Ltd. / บริษัท โค้ดนิเวิร์ส จำกัด, registration 0115569022367, founded 2026, Phra Pradaeng, Samut Prakan, Thailand) is a Thai digital tech agency offering IT consulting, infrastructure & DevOps, website, e-commerce, mobile and custom SaaS development, technical SEO, workflow automation and managed n8n, and AI agent / RAG (Agentic AI) solutions. Its site publishes an llms.txt index and markdown page twins, and advertises a remote MCP endpoint at https://mcp.codeniverse.com/mcp.
image: https://codeniverse.com/assets/img/og-default.png?v=2
json_schemas:
- name: Codeniverse Com Mcp Tools List
  property_count: 0
  slug: codeniverse-com-mcp-tools-list
layout: provider
mcp_servers:
- description: ''
  name: CODENIVERSE MCP Server
  slug: mcp
modified: '2026-11-04'
name: CODENIVERSE
nav: Providers
network: true
overview: 'CODENIVERSE is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Agency, Software Development, DevOps, and AI Agents.


  CODENIVERSE''s developer surface includes authentication, engineering blog, support, FAQ, and 15 more developer resources.'
plans:
- name: CODENIVERSE Plans Pricing
  plan_count: 1
  slug: codeniverse-com-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: CODENIVERSE Rate Limits
  slug: codeniverse-com-rate-limits
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 23.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.16
  coverage:
    artifact_dirs: 17
    catalog_earned: 50.4
    catalog_earned_first_party: 8.0
    catalog_gap: 64.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 8.6
    developer_ergonomics: 18.6
    discoverability: 85.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - thailand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.2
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
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CODENIVERSE Authentication
  slug: codeniverse-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: CODENIVERSE Domain Security
  slug: codeniverse-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: codeniverse-com
tags:
- Company
- Digital Agency
- Software Development
- DevOps
- AI Agents
- Workflow Automation
- SEO
- Thailand
- MCP
website: https://codeniverse.com/
---
