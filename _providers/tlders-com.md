---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: TLDers Agentic Access
  operation_count: 18
  slug: tlders-com-agentic-access
  summary_line: 18 operations · 1 acting
api_count: 1
apis:
- description: Domain registration, renewal and transfer price comparison API.
  name: TLDers Domain Pricing API
  slug: tlders-domain-pricing-api
- baseURL: https://www.tlders.com
  baseurl_source: declared
  description: Your key, quota and service status
  name: TLDers Account API
  slug: tlders-com-account-api
- baseURL: https://www.tlders.com
  baseurl_source: declared
  description: Live domain availability lookups
  name: TLDers Availability API
  slug: tlders-com-availability-api
- baseURL: https://www.tlders.com
  baseurl_source: declared
  description: Every price in one call
  name: TLDers Bulk API
  slug: tlders-com-bulk-api
- baseURL: https://www.tlders.com
  baseurl_source: declared
  description: WHOIS/RDAP, DNS, SSL and website status for any domain
  name: TLDers Domains API
  slug: tlders-com-domains-api
- baseURL: https://www.tlders.com
  baseurl_source: declared
  description: Active registrar discount codes
  name: TLDers Promos API
  slug: tlders-com-promos-api
- baseURL: https://www.tlders.com
  baseurl_source: declared
  description: Domain registrars we track
  name: TLDers Registrars API
  slug: tlders-com-registrars-api
- baseURL: https://www.tlders.com
  baseurl_source: declared
  description: Extensions and their prices
  name: TLDers TLDs API
  slug: tlders-com-tlds-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/tlders-com/agentic-access/tlders-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tlders-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/tlders-com/rules/tlders-com-rules.yml
  title: ''
  type: Spectral
  url: rules/tlders-com-rules.yml
- group: design
  href: https://artifacts.apis.io/tlders-com/json-ld/tlders-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tlders-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/tlders-com/vocabulary/tlders-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tlders-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tlders-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tlders-com/data-model/tlders-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tlders-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/tlders-com/errors/tlders-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tlders-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tlders-com/conformance/tlders-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tlders-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tlders-com/llms/tlders-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tlders-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/tlders-com/mcp/tlders-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tlders-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/tlders-com/well-known/tlders-com-tlders-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tlders-com-tlders-security.txt
- group: auth
  href: https://artifacts.apis.io/tlders-com/well-known/tlders-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tlders-com-security.txt
- group: agent
  href: https://artifacts.apis.io/tlders-com/well-known/tlders-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tlders-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tlders-com/hosts/tlders-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tlders-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tlders-com/vendors/tlders-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tlders-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.tlders.com/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tlders.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.tlders.com/help
- group: auth
  title: ''
  type: Security
  url: https://www.tlders.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tlders.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.tlders.com/news
- group: other
  title: ''
  type: Leadership
  url: https://www.tlders.com/team
- group: company
  title: ''
  type: Blog
  url: https://www.tlders.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://www.tlders.com/developers
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TLDers
- group: auth
  href: https://artifacts.apis.io/tlders-com/authentication/tlders-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tlders-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tlders-com/security/tlders-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tlders-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tlders-com/security/tlders-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tlders-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tlders.com/
created: '2026-11-26'
description: TLDers provides a comprehensive domain price comparison service, aggregating registration, renewal and transfer prices for over 1,100 domain extensions across more than 145 registrars. The platform updates prices daily, offers promotional codes, and includes tools for searching, categorizing, and comparing TLDs to help users find the cheapest and most suitable domain options.
image: https://www.tlders.com/opengraph-image
jsonld:
- class_count: 13
  name: Tlders Com Context
  property_count: 78
  slug: tlders-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.tlders.com.
  name: TLDers MCP Server
  slug: tlders-com-mcp-yml
modified: '2026-11-26'
name: TLDers
nav: Providers
network: true
overview: 'TLDers publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Availability API, Bulk API, and 5 more. Tagged areas include Company, Domain, Pricing, Comparison, and TLD.


  The TLDers catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TLDers'' developer surface includes support, engineering blog, API reference, authentication, and 25 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: TLDers API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: tlders-com-rules
score:
  band: developing
  composite: 42.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.29
  coverage:
    artifact_dirs: 21
    catalog_earned: 53.8
    catalog_earned_first_party: 0.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 65.8
    developer_ergonomics: 27.3
    discoverability: 88.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: TLDers Authentication
  slug: tlders-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: TLDers Domain Security
  slug: tlders-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: TLDers Vulnerability Disclosure
  slug: tlders-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: tlders-com-check-availability
  slug: tlders-com-check-availability
  url: https://artifacts.apis.io/tlders-com/skills/tlders-com-check-availability.md
slug: tlders-com
tags:
- Company
- Domain
- Pricing
- Comparison
- TLD
website: https://www.tlders.com/
---
