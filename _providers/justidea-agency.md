---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 60.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: JustIdea Agentic Access
  operation_count: 20
  slug: justidea-agency-agentic-access
  summary_line: 20 operations · 2 acting
api_count: 1
apis:
- baseURL: https://justidea.agency
  baseurl_source: declared
  description: Agent identity and batch reads.
  name: JustIdea Agents API
  slug: justidea-agency-agents-api
- baseURL: https://justidea.agency
  baseurl_source: declared
  description: How a person can reach JustIdea Agency.
  name: JustIdea Contact API
  slug: justidea-agency-contact-api
- baseURL: https://justidea.agency
  baseurl_source: declared
  description: Search and read public pages.
  name: JustIdea Content API
  slug: justidea-agency-content-api
- baseURL: https://justidea.agency
  baseurl_source: declared
  description: API description and status.
  name: JustIdea Meta API
  slug: justidea-agency-meta-api
- baseURL: https://justidea.agency
  baseurl_source: declared
  description: Services and their published starting prices.
  name: JustIdea Offer API
  slug: justidea-agency-offer-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/justidea-agency/capabilities/justidea-agency-capability-edges.yml
  title: JustIdea Business Capability Map
  type: CapabilityMap
  url: capabilities/justidea-agency-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/justidea-agency/agentic-access/justidea-agency-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/justidea-agency-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/justidea-agency/plans/justidea-agency-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/justidea-agency-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/justidea-agency/rules/justidea-agency-rules.yml
  title: ''
  type: Spectral
  url: rules/justidea-agency-rules.yml
- group: design
  href: https://artifacts.apis.io/justidea-agency/json-ld/justidea-agency-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/justidea-agency-context.jsonld
- group: design
  href: https://artifacts.apis.io/justidea-agency/vocabulary/justidea-agency-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/justidea-agency-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/justidea-agency/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/justidea-agency/data-model/justidea-agency-data-model.yml
  title: ''
  type: DataModel
  url: data-model/justidea-agency-data-model.yml
- group: design
  href: https://artifacts.apis.io/justidea-agency/conventions/justidea-agency-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/justidea-agency-conventions.yml
- group: design
  href: https://artifacts.apis.io/justidea-agency/conventions/justidea-agency-conventions.yml
  title: ''
  type: Conventions
  url: conventions/justidea-agency-conventions.yml
- group: auth
  href: https://artifacts.apis.io/justidea-agency/security/justidea-agency-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/justidea-agency-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/justidea-agency/errors/justidea-agency-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/justidea-agency-problem-types.yml
- group: design
  href: https://artifacts.apis.io/justidea-agency/conformance/justidea-agency-conformance.yml
  title: ''
  type: Conformance
  url: conformance/justidea-agency-conformance.yml
- group: agent
  href: https://artifacts.apis.io/justidea-agency/llms/justidea-agency-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/justidea-agency-llms.txt
- group: agent
  href: https://artifacts.apis.io/justidea-agency/mcp/justidea-agency-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/justidea-agency-mcp.yml
- group: auth
  href: https://artifacts.apis.io/justidea-agency/well-known/justidea-agency-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/justidea-agency-security.txt
- group: agent
  href: https://artifacts.apis.io/justidea-agency/well-known/justidea-agency-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/justidea-agency-well-known.yml
- group: other
  href: https://artifacts.apis.io/justidea-agency/hosts/justidea-agency-hosts.yml
  title: ''
  type: Hosts
  url: hosts/justidea-agency-hosts.yml
- group: other
  href: https://artifacts.apis.io/justidea-agency/vendors/justidea-agency-vendors.yml
  title: ''
  type: Vendors
  url: vendors/justidea-agency-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://justidea.agency/en/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://justidea.agency/en/pricing/
- group: company
  title: ''
  type: Blog
  url: https://justidea.agency/pl/blog/
- group: auth
  href: https://artifacts.apis.io/justidea-agency/scopes/justidea-agency-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/justidea-agency-scopes.yml
- group: auth
  href: https://artifacts.apis.io/justidea-agency/authentication/justidea-agency-authentication.yml
  title: ''
  type: Authentication
  url: authentication/justidea-agency-authentication.yml
- group: auth
  href: https://artifacts.apis.io/justidea-agency/security/justidea-agency-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/justidea-agency-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/justidea-agency/security/justidea-agency-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/justidea-agency-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://justidea.agency/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://justidea.agency/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://justidea.agency/.well-known/skills/index.json
created: '2026-11-13'
description: JustIdea is a Polish e‑commerce agency that helps online stores grow through development, design, SEO, advertising, analytics and AI‑driven tools. They specialize in PrestaShop and WooCommerce platforms, offering services such as custom module development, migrations, integrations, performance optimisation, and post‑launch support. The agency also provides AI visibility checking, analytics scanning, and consulting to improve store performance and sales.
image: https://justidea.agency/og/pl.png
json_schemas:
- name: AgentIdentity
  property_count: 5
  slug: justidea-agency-agent-identity
- name: ApiRoot
  property_count: 11
  slug: justidea-agency-api-root
- name: BatchRequest
  property_count: 1
  slug: justidea-agency-batch-request
- name: ContactOptions
  property_count: 7
  slug: justidea-agency-contact-options
- name: PageContent
  property_count: 7
  slug: justidea-agency-page-content
- name: Services
  property_count: 5
  slug: justidea-agency-services
jsonld:
- class_count: 12
  name: Justidea Agency Context
  property_count: 50
  slug: justidea-agency-context
layout: provider
mcp_servers:
- description: Remote MCP server at justidea.agency.
  name: JustIdea MCP Server
  slug: justidea-agency-mcp-yml
modified: '2026-11-13'
name: JustIdea
nav: Providers
network: true
overview: 'JustIdea publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Agents API, Contact API, Content API, and 2 more. Tagged areas include E-Commerce, Agency, Poland, PrestaShop, and WooCommerce.


  The JustIdea catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  JustIdea''s developer surface includes pricing, engineering blog, authentication, and 26 more developer resources.'
plans:
- name: JustIdea Plans Pricing
  plan_count: 12
  slug: justidea-agency-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: JustIdea API Rules
  rule_count: 66
  severity_counts:
    error: 64
    hint: 0
    info: 1
    warn: 1
  slug: justidea-agency-rules
scopes:
- name: JustIdea Scopes
  scope_count: 1
  slug: justidea-agency-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: developing
  composite: 45.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.54
      facet: regulatory
      mean: 15.1
      score: 38.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.17
  coverage:
    artifact_dirs: 28
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 73.2
    developer_ergonomics: 15.7
    discoverability: 85.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - poland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/justidea-agency/justidea-agency-2026-12-08T222230.png
security:
- kind: authentication
  name: JustIdea Authentication
  slug: justidea-agency-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: JustIdea Domain Security
  slug: justidea-agency-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: JustIdea Vulnerability Disclosure
  slug: justidea-agency-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: justidea-agency-get-agent-identity-and-batch-read
  slug: justidea-agency-get-agent-identity-and-batch-read
  url: https://artifacts.apis.io/justidea-agency/skills/justidea-agency-get-agent-identity-and-batch-read.md
slug: justidea-agency
tags:
- E-Commerce
- Agency
- Poland
- PrestaShop
- WooCommerce
website: https://justidea.agency/
---
