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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Saaskly Agentic Access
  operation_count: 21
  slug: saaskly-com-agentic-access
  summary_line: 21 operations · 4 acting
api_count: 1
apis:
- baseURL: https://saaskly.com
  baseurl_source: declared
  description: Comparison articles, buying guides, reviews
  name: Saaskly Articles API
  slug: saaskly-com-articles-api
- baseURL: https://saaskly.com
  baseurl_source: declared
  description: Software categories
  name: Saaskly Categories API
  slug: saaskly-com-categories-api
- baseURL: https://saaskly.com
  baseurl_source: declared
  description: Machine-readable indexes and manifests
  name: Saaskly Discovery API
  slug: saaskly-com-discovery-api
- baseURL: https://saaskly.com
  baseurl_source: declared
  description: Every public HTML page as Markdown — append `.md` to the path
  name: Saaskly Markdown mirrors API
  slug: saaskly-com-markdown-mirrors-api
- baseURL: https://saaskly.com
  baseurl_source: declared
  description: Policy and about pages
  name: Saaskly Pages API
  slug: saaskly-com-pages-api
- baseURL: https://saaskly.com
  baseurl_source: declared
  description: Reviewed software providers (one per vendor per category)
  name: Saaskly Providers API
  slug: saaskly-com-providers-api
- baseURL: https://saaskly.com
  baseurl_source: declared
  description: The Readiness API from Saaskly — 2 operation(s) for readiness.
  name: Saaskly Readiness API
  slug: saaskly-com-readiness-api
- baseURL: https://saaskly.com
  baseurl_source: declared
  description: Vendor self-service (the only write surface)
  name: Saaskly Vendor portal API
  slug: saaskly-com-vendor-portal-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/saaskly-com/capabilities/saaskly-com-capability-edges.yml
  title: Saaskly Business Capability Map
  type: CapabilityMap
  url: capabilities/saaskly-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/saaskly-com/agentic-access/saaskly-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/saaskly-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/saaskly-com/plans/saaskly-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/saaskly-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/saaskly-com/rules/saaskly-com-rules.yml
  title: ''
  type: Spectral
  url: rules/saaskly-com-rules.yml
- group: design
  href: https://artifacts.apis.io/saaskly-com/json-ld/saaskly-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/saaskly-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/saaskly-com/vocabulary/saaskly-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/saaskly-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/saaskly-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/saaskly-com/data-model/saaskly-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/saaskly-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/saaskly-com/conventions/saaskly-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/saaskly-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/saaskly-com/conventions/saaskly-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/saaskly-com-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://saaskly.com/api-deprecation-policy
- group: design
  href: https://artifacts.apis.io/saaskly-com/lifecycle/saaskly-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/saaskly-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/saaskly-com/errors/saaskly-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/saaskly-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/saaskly-com/conformance/saaskly-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/saaskly-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/saaskly-com/llms/saaskly-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/saaskly-com-llms.txt
- group: build
  href: https://artifacts.apis.io/saaskly-com/mcp/saaskly-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/saaskly-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/saaskly-com/mcp/saaskly-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/saaskly-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/saaskly-com/well-known/saaskly-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/saaskly-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/saaskly-com/hosts/saaskly-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/saaskly-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/saaskly-com/vendors/saaskly-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/saaskly-com-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://saaskly.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://saaskly.com/news
- group: start
  title: ''
  type: Login
  url: https://saaskly.com/portal/login
- group: auth
  href: https://artifacts.apis.io/saaskly-com/security/saaskly-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/saaskly-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://saaskly.com/
- group: docs
  title: ''
  type: Documentation
  url: https://saaskly.com/developers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://saaskly.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://saaskly.com/terms
created: '2026-11-23'
description: Saaskly provides honest verdicts and rankings of business software across categories such as marketing, SEO, social media, content creation, CMS, cloud management, email, VoIP, domain names, VPS, GPU compute, VPN, password managers, antivirus, CRM, and accounting. It publishes editorial reviews, comparisons, pricing information, and an AI readiness score, helping businesses choose the right tools. Saaskly is a trading name of Next Generation ICT LTD, registered in England and Wales.
image: https://saaskly.com/brand/og-default.png
json_schemas:
- name: Article
  property_count: 10
  slug: saaskly-com-article
- name: CategorySlug
  property_count: 0
  slug: saaskly-com-category-slug
- name: Page
  property_count: 5
  slug: saaskly-com-page
- name: ProviderBatch
  property_count: 4
  slug: saaskly-com-provider-batch
- name: Provider
  property_count: 19
  slug: saaskly-com-provider
- name: ReadinessScan
  property_count: 14
  slug: saaskly-com-readiness-scan
jsonld:
- class_count: 11
  name: Saaskly Com Context
  property_count: 59
  slug: saaskly-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at saaskly.com.
  name: Saaskly MCP Server
  slug: saaskly-com-mcp-yml
modified: '2026-11-23'
name: Saaskly
nav: Providers
network: true
overview: 'Saaskly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Articles API, Categories API, Discovery API, and 5 more. Tagged areas include Software-as-a-Service, Business Software, Rankings, Reviews, and Artificial Intelligence.


  The Saaskly catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Saaskly''s developer surface includes pricing, documentation, and 26 more developer resources.'
plans:
- name: Saaskly Plans Pricing
  plan_count: 6
  slug: saaskly-com-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Saaskly API Rules
  rule_count: 55
  severity_counts:
    error: 49
    hint: 0
    info: 3
    warn: 3
  slug: saaskly-com-rules
score:
  band: developing
  composite: 44.1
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
    base: 45.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.08
  coverage:
    artifact_dirs: 25
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 66.6
    developer_ergonomics: 11.0
    discoverability: 86.7
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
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
  name: Saaskly Domain Security
  slug: saaskly-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
skill_count: 2
skills:
- name: saaskly-com-fetch-providers
  slug: saaskly-com-fetch-providers
  url: https://artifacts.apis.io/saaskly-com/skills/saaskly-com-fetch-providers.md
- name: saaskly-com-readiness-scan
  slug: saaskly-com-readiness-scan
  url: https://artifacts.apis.io/saaskly-com/skills/saaskly-com-readiness-scan.md
slug: saaskly-com
tags:
- Software-as-a-Service
- Business Software
- Rankings
- Reviews
- Artificial Intelligence
website: https://saaskly.com/
---
