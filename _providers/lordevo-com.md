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
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: self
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
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 0
  name: Lordevo Agentic Access
  operation_count: 103
  slug: lordevo-com-agentic-access
  summary_line: 103 operations · 27 acting
api_count: 2
apis:
- baseURL: https://lordevo.com
  baseurl_source: declared
  description: 'Free, read-only API over the Lordevo directory of agent-callable services: search and compare services, list verified services and categories, and read service detail records. Also exposed as a remote'
  name: Lordevo Agent Directory API
  slug: agent-directory-api
- baseURL: https://shop.lordevo.com
  baseurl_source: declared
  description: Pay-per-call API for website SEO, security, DNS, agent-readiness and site-report checks, paid per call with x402 (USDC on Base), with a free preflight and a small free daily trial on low-priced tools.
  name: Lordevo Shop API (x402)
  slug: shop-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/lordevo-com/agentic-access/lordevo-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lordevo-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/lordevo-com/rules/lordevo-com-rules.yml
  title: ''
  type: Spectral
  url: rules/lordevo-com-rules.yml
- group: design
  href: https://artifacts.apis.io/lordevo-com/json-ld/lordevo-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lordevo-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/lordevo-com/vocabulary/lordevo-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lordevo-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lordevo-com/data-model/lordevo-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lordevo-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/lordevo-com/errors/lordevo-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lordevo-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lordevo-com/conformance/lordevo-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lordevo-com-conformance.yml
- group: docs
  title: ''
  type: APIReference
  url: https://lordevo.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/lordevo-com/well-known/lordevo-com-blog-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lordevo-com-blog-security.txt
- group: agent
  href: https://artifacts.apis.io/lordevo-com/llms/lordevo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lordevo-com-llms.txt
- group: other
  href: https://artifacts.apis.io/lordevo-com/a2a/lordevo-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/lordevo-com-a2a.yml
- group: auth
  href: https://artifacts.apis.io/lordevo-com/well-known/lordevo-com-shop-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lordevo-com-shop-security.txt
- group: auth
  href: https://artifacts.apis.io/lordevo-com/well-known/lordevo-com-seo-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lordevo-com-seo-security.txt
- group: auth
  href: https://artifacts.apis.io/lordevo-com/well-known/lordevo-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lordevo-com-security.txt
- group: auth
  href: https://artifacts.apis.io/lordevo-com/well-known/lordevo-com-pentest-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lordevo-com-pentest-security.txt
- group: agent
  href: https://artifacts.apis.io/lordevo-com/well-known/lordevo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lordevo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/lordevo-com/hosts/lordevo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lordevo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lordevo-com/vendors/lordevo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lordevo-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://seo.lordevo.com/terms
- group: auth
  title: ''
  type: Security
  url: https://blog.lordevo.com/tag/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://seo.lordevo.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://seo.lordevo.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://lordevo.com/press
- group: company
  title: ''
  type: Blog
  url: https://blog.lordevo.com/
- group: auth
  href: https://artifacts.apis.io/lordevo-com/security/lordevo-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lordevo-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lordevo-com/security/lordevo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lordevo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lordevo.com
- group: docs
  title: ''
  type: Documentation
  url: https://shop.lordevo.com/openapi.json
created: '2026-12-09'
description: Lordevo provides independent SEO and website security services, offering free scans, detailed audits, and ongoing protection plans for businesses. Their platform helps improve search visibility, safeguard against common attacks, and delivers actionable guidance through guides, tools, and a shop for AI‑agent checks.
image: https://lordevo.com/static/og-main.png?v=20261104agents
json_schemas:
- name: website-security-scan/safe answer (security-safe/1 or security-safe/2)
  property_count: 24
  slug: lordevo-com-security-safe1
- name: seo-audit/standard answer (seo-audit/1)
  property_count: 27
  slug: lordevo-com-seo-audit1
- name: site-report/1
  property_count: 12
  slug: lordevo-com-site-report1
jsonld:
- class_count: 3
  name: Lordevo Com Context
  property_count: 36
  slug: lordevo-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at shop.lordevo.com.
  name: Lordevo MCP servers
  slug: lordevo-mcp-servers
modified: '2026-12-19'
name: Lordevo
nav: Providers
network: true
overview: 'Lordevo publishes 2 API contracts indexed on the [APIs.io](https://apis.io/) network: Agent Directory API and Shop API (x402). Tagged areas include Company, SEO, Security, Websites, and Malaysia.


  The Lordevo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Lordevo''s developer surface includes API reference, pricing, engineering blog, documentation, and 24 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Lordevo API Rules
  rule_count: 51
  severity_counts:
    error: 37
    hint: 0
    info: 3
    warn: 11
  slug: lordevo-com-rules
score:
  band: developing
  composite: 42.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.04
      facet: regulatory
      mean: 15.1
      score: 28.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.37
  coverage:
    artifact_dirs: 21
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 69.4
    developer_ergonomics: 30.2
    discoverability: 86.7
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - malaysia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 42.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Lordevo Domain Security
  slug: lordevo-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Lordevo Vulnerability Disclosure
  slug: lordevo-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: lordevo-com
tags:
- Company
- SEO
- Security
- Websites
- Malaysia
website: https://lordevo.com
---
