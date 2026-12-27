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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Sendpaper Agentic Access
  operation_count: 16
  slug: sendmypaper-com-agentic-access
  summary_line: 16 operations · 10 acting
api_count: 1
apis:
- baseURL: https://sendmypaper.com/v1
  baseurl_source: declared
  description: The Enterprise Inquiries API from Sendpaper — 1 operation(s) for enterprise inquiries.
  name: Sendpaper Enterprise Inquiries API
  slug: sendmypaper-com-enterprise-inquiries-api
- baseURL: https://sendmypaper.com/v1
  baseurl_source: declared
  description: The Letters API from Sendpaper — 1 operation(s) for letters.
  name: Sendpaper Letters API
  slug: sendmypaper-com-letters-api
- baseURL: https://sendmypaper.com/v1
  baseurl_source: declared
  description: The Orders API from Sendpaper — 3 operation(s) for orders.
  name: Sendpaper Orders API
  slug: sendmypaper-com-orders-api
- baseURL: https://sendmypaper.com/v1
  baseurl_source: declared
  description: The Postcards API from Sendpaper — 1 operation(s) for postcards.
  name: Sendpaper Postcards API
  slug: sendmypaper-com-postcards-api
- baseURL: https://sendmypaper.com/v1
  baseurl_source: declared
  description: The Pricing API from Sendpaper — 1 operation(s) for pricing.
  name: Sendpaper Pricing API
  slug: sendmypaper-com-pricing-api
- baseURL: https://sendmypaper.com/v1
  baseurl_source: declared
  description: The Products API from Sendpaper — 1 operation(s) for products.
  name: Sendpaper Products API
  slug: sendmypaper-com-products-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/sendmypaper-com/agentic-access/sendmypaper-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sendmypaper-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/sendmypaper-com/plans/sendmypaper-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sendmypaper-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sendmypaper-com/rules/sendmypaper-com-rules.yml
  title: ''
  type: Spectral
  url: rules/sendmypaper-com-rules.yml
- group: design
  href: https://artifacts.apis.io/sendmypaper-com/json-ld/sendmypaper-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sendmypaper-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/sendmypaper-com/vocabulary/sendmypaper-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sendmypaper-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sendmypaper-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sendmypaper-com/data-model/sendmypaper-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sendmypaper-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/sendmypaper-com/conventions/sendmypaper-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/sendmypaper-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/sendmypaper-com/conventions/sendmypaper-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sendmypaper-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/sendmypaper-com/errors/sendmypaper-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sendmypaper-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sendmypaper-com/conformance/sendmypaper-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sendmypaper-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sendmypaper-com/llms/sendmypaper-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sendmypaper-com-llms.txt
- group: other
  href: https://artifacts.apis.io/sendmypaper-com/a2a/sendmypaper-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/sendmypaper-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/sendmypaper-com/mcp/sendmypaper-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sendmypaper-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/sendmypaper-com/hosts/sendmypaper-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sendmypaper-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sendmypaper-com/vendors/sendmypaper-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sendmypaper-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sendmypaper-com/security/sendmypaper-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sendmypaper-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sendmypaper.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sendmypaper.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sendmypaper.com/api/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sendmypaper.com/quickstart
- group: operate
  title: ''
  type: Support
  url: mailto:support@sendmypaper.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sendmypaper.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sendmypaper.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ryan-tish/sendpaper-plugin
created: '2026-11-24'
description: Sendpaper provides a physical mail service for AI agents, allowing developers to programmatically send postcards, letters, and certified mail via a REST API. The platform integrates with popular AI tools such as OpenAI Codex, Anthropic Claude, and Muse Code, offering quickstart guides, pricing per piece, and enterprise bulk options. It includes machine‑readable resources like /openapi.json and /llms.txt, and supports agent‑driven payments through Stripe. The service targets US addresses and offers express delivery, making it easy for AI‑powered applications to handle real‑world correspondence.
image: https://docs.sendmypaper.com/logo/icon-512.png
json_schemas:
- name: Batch
  property_count: 2
  slug: sendmypaper-com-batch
- name: CreateLetter
  property_count: 8
  slug: sendmypaper-com-create-letter
- name: CreatePostcard
  property_count: 8
  slug: sendmypaper-com-create-postcard
- name: EnterpriseInquiry
  property_count: 7
  slug: sendmypaper-com-enterprise-inquiry
- name: Order
  property_count: 19
  slug: sendmypaper-com-order
- name: Product
  property_count: 6
  slug: sendmypaper-com-product
jsonld:
- class_count: 9
  name: Sendmypaper Com Context
  property_count: 43
  slug: sendmypaper-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at sendmypaper.com.
  name: Sendpaper MCP Server
  slug: sendmypaper-com-mcp-yml
modified: '2026-11-24'
name: Sendpaper
nav: Providers
network: true
overview: 'Sendpaper publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Enterprise Inquiries API, Letters API, Orders API, and 3 more. Tagged areas include Company, Artificial Intelligence, Mail, and Automation.


  The Sendpaper catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sendpaper''s developer surface includes documentation, API reference, getting-started guide, support, and 21 more developer resources.'
plans:
- name: Sendpaper Plans Pricing
  plan_count: 3
  slug: sendmypaper-com-plans-pricing
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Sendpaper API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: sendmypaper-com-rules
score:
  band: developing
  composite: 42.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.21
  coverage:
    artifact_dirs: 24
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 67.9
    developer_ergonomics: 38.8
    discoverability: 66.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Sendpaper Domain Security
  slug: sendmypaper-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: list-products
  slug: sendmypaper-com-list-products
  url: https://artifacts.apis.io/sendmypaper-com/skills/sendmypaper-com-list-products.md
slug: sendmypaper-com
tags:
- Company
- Artificial Intelligence
- Mail
- Automation
website: https://sendmypaper.com/
---
