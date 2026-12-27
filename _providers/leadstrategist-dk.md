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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Lead Strategist Agentic Access
  operation_count: 6
  slug: leadstrategist-dk-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL: https://leadstrategist.dk/api/v1
  baseurl_source: declared
  description: The account API from Lead Strategist — 1 operation(s) for account.
  name: Lead Strategist Account API
  slug: leadstrategist-dk-account-api
- baseURL: https://leadstrategist.dk/api/v1
  baseurl_source: declared
  description: The companies API from Lead Strategist — 3 operation(s) for companies.
  name: Lead Strategist Companies API
  slug: leadstrategist-dk-companies-api
- baseURL: https://leadstrategist.dk/api/v1
  baseurl_source: declared
  description: The meta API from Lead Strategist — 2 operation(s) for meta.
  name: Lead Strategist Meta API
  slug: leadstrategist-dk-meta-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/leadstrategist-dk/capabilities/leadstrategist-dk-capability-edges.yml
  title: Lead Strategist Business Capability Map
  type: CapabilityMap
  url: capabilities/leadstrategist-dk-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/leadstrategist-dk/agentic-access/leadstrategist-dk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/leadstrategist-dk-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/leadstrategist-dk/plans/leadstrategist-dk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/leadstrategist-dk-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/leadstrategist-dk/rules/leadstrategist-dk-rules.yml
  title: ''
  type: Spectral
  url: rules/leadstrategist-dk-rules.yml
- group: design
  href: https://artifacts.apis.io/leadstrategist-dk/json-ld/leadstrategist-dk-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/leadstrategist-dk-context.jsonld
- group: design
  href: https://artifacts.apis.io/leadstrategist-dk/vocabulary/leadstrategist-dk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/leadstrategist-dk-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/leadstrategist-dk/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/leadstrategist-dk/data-model/leadstrategist-dk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/leadstrategist-dk-data-model.yml
- group: design
  href: https://artifacts.apis.io/leadstrategist-dk/conventions/leadstrategist-dk-conventions.yml
  title: ''
  type: Conventions
  url: conventions/leadstrategist-dk-conventions.yml
- group: auth
  href: https://artifacts.apis.io/leadstrategist-dk/authentication/leadstrategist-dk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/leadstrategist-dk-authentication.yml
- group: design
  href: https://artifacts.apis.io/leadstrategist-dk/errors/leadstrategist-dk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/leadstrategist-dk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/leadstrategist-dk/conformance/leadstrategist-dk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/leadstrategist-dk-conformance.yml
- group: agent
  href: https://artifacts.apis.io/leadstrategist-dk/llms/leadstrategist-dk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leadstrategist-dk-llms.txt
- group: agent
  href: https://artifacts.apis.io/leadstrategist-dk/well-known/leadstrategist-dk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/leadstrategist-dk-well-known.yml
- group: other
  href: https://artifacts.apis.io/leadstrategist-dk/hosts/leadstrategist-dk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/leadstrategist-dk-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://leadstrategist.dk/login
- group: docs
  title: ''
  type: APIReference
  url: https://leadstrategist.dk/llms.txt
- group: auth
  href: https://artifacts.apis.io/leadstrategist-dk/security/leadstrategist-dk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leadstrategist-dk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://leadstrategist.dk/
- group: docs
  title: ''
  type: Documentation
  url: https://leadstrategist.dk/docs/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://leadstrategist.dk/priser
- group: company
  title: ''
  type: Blog
  url: https://leadstrategist.dk/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://leadstrategist.dk/vilkaar
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://leadstrategist.dk/privatlivspolitik
- group: operate
  title: ''
  type: Support
  url: https://leadstrategist.dk/support
created: '2026-11-15'
description: Lead Strategist provides read‑only access to Danish company (CVR) and financial data via AI assistants such as ChatGPT, Claude and Cursor. Users can query millions of Danish firms, filter by industry, size or status, and retrieve key financial figures directly within their AI workflows. The service is free in beta, offering 20 000 credits per month per verified email account, with paid plans for higher usage. Data is refreshed daily from the official CVR register and financial statements are parsed from public reports.
image: https://leadstrategist.dk/opengraph-image.png
json_schemas:
- name: Company
  property_count: 30
  slug: leadstrategist-dk-company
- name: CompanySummary
  property_count: 20
  slug: leadstrategist-dk-company-summary
- name: FinancialStatement
  property_count: 12
  slug: leadstrategist-dk-financial-statement
- name: Health
  property_count: 4
  slug: leadstrategist-dk-health
- name: Usage
  property_count: 9
  slug: leadstrategist-dk-usage
jsonld:
- class_count: 5
  name: Leadstrategist Dk Context
  property_count: 46
  slug: leadstrategist-dk-context
layout: provider
modified: '2026-11-15'
name: Lead Strategist
nav: Providers
network: true
overview: 'Lead Strategist publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Account API, Companies API, and Meta API. Tagged areas include Artificial Intelligence, Data, Finance, Denmark, and CVR.


  The Lead Strategist catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Lead Strategist''s developer surface includes authentication, API reference, documentation, pricing, engineering blog, support, and 19 more developer resources.'
plans:
- name: Lead Strategist Plans Pricing
  plan_count: 4
  slug: leadstrategist-dk-plans-pricing
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Lead Strategist API Rules
  rule_count: 49
  severity_counts:
    error: 46
    hint: 0
    info: 2
    warn: 1
  slug: leadstrategist-dk-rules
score:
  band: developing
  composite: 50.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 49.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.08
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 68.5
    developer_ergonomics: 41.2
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - denmark
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 50.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: unknown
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
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/leadstrategist-dk/leadstrategist-dk-2026-12-08T224144.png
security:
- kind: authentication
  name: Lead Strategist Authentication
  slug: leadstrategist-dk-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Lead Strategist Domain Security
  slug: leadstrategist-dk-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: get-company
  slug: leadstrategist-dk-get-company
  url: https://artifacts.apis.io/leadstrategist-dk/skills/leadstrategist-dk-get-company.md
- name: get-company
  slug: leadstrategist-dk-getCompany
  url: https://artifacts.apis.io/leadstrategist-dk/skills/leadstrategist-dk-getCompany.md
slug: leadstrategist-dk
tags:
- Artificial Intelligence
- Data
- Finance
- Denmark
- CVR
website: https://leadstrategist.dk/
---
