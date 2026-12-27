---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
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
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 57.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: upscrape-com Agentic Access
  operation_count: 4
  slug: upscrape-com-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: https://api.upscrape.com
  baseurl_source: declared
  description: The Pinterest API from upscrape-com — 1 operation(s) for pinterest.
  name: upscrape-com Pinterest API
  slug: upscrape-com-pinterest-api
- baseURL: https://api.upscrape.com
  baseurl_source: declared
  description: The System API from upscrape-com — 3 operation(s) for system.
  name: upscrape-com System API
  slug: upscrape-com-system-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/upscrape-com/capabilities/upscrape-com-capability-edges.yml
  title: upscrape-com Business Capability Map
  type: CapabilityMap
  url: capabilities/upscrape-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/upscrape-com/agentic-access/upscrape-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/upscrape-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/upscrape-com/plans/upscrape-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/upscrape-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/upscrape-com/rules/upscrape-com-rules.yml
  title: ''
  type: Spectral
  url: rules/upscrape-com-rules.yml
- group: design
  href: https://artifacts.apis.io/upscrape-com/json-ld/upscrape-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/upscrape-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/upscrape-com/vocabulary/upscrape-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/upscrape-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/upscrape-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/upscrape-com/data-model/upscrape-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/upscrape-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/upscrape-com/conventions/upscrape-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/upscrape-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/upscrape-com/conventions/upscrape-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/upscrape-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/upscrape-com/security/upscrape-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/upscrape-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/upscrape-com/authentication/upscrape-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/upscrape-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/upscrape-com/errors/upscrape-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/upscrape-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/upscrape-com/conformance/upscrape-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/upscrape-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/upscrape-com/llms/upscrape-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/upscrape-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/upscrape-com/well-known/upscrape-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/upscrape-com-security.txt
- group: auth
  href: https://artifacts.apis.io/upscrape-com/well-known/upscrape-com-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/upscrape-com-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/upscrape-com/well-known/upscrape-com-data-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/upscrape-com-data-security.txt
- group: auth
  href: https://artifacts.apis.io/upscrape-com/well-known/upscrape-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/upscrape-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/upscrape-com/well-known/upscrape-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/upscrape-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/upscrape-com/hosts/upscrape-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/upscrape-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/upscrape-com/vendors/upscrape-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/upscrape-com-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://docs.upscrape.com/docs/website/extract
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Upscrape
- group: auth
  href: https://artifacts.apis.io/upscrape-com/security/upscrape-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/upscrape-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/upscrape-com/security/upscrape-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/upscrape-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://upscrape.com/
created: '2026-10-31'
description: Upscrape provides a Web Scraping API and MCP server that delivers live data from over 60 platforms—including e-commerce, social media, and mapping services—through a single endpoint. It offers tools for extracting page content, generating markdown, crawling sitemaps, and capturing screenshots. The service is designed for AI agents and developers, featuring transparent pricing, a quick‑start guide, and extensive documentation.
image: https://upscrape.com/images/og/upscrape.png?v=92c57a5c8b61
json_schemas:
- name: AsyncResponse
  property_count: 2
  slug: upscrape-com-async-response
- name: PinsRequest
  property_count: 1
  slug: upscrape-com-pins-request
- name: PinsResponse
  property_count: 1
  slug: upscrape-com-pins-response
jsonld:
- class_count: 4
  name: Upscrape Com Context
  property_count: 6
  slug: upscrape-com-context
layout: provider
modified: '2026-10-31'
name: upscrape-com
nav: Providers
network: true
overview: 'upscrape-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Pinterest API and System API. Tagged areas include Company, Web Scraping, Data Extraction, AI Integration, and MCP.


  The upscrape-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  upscrape-com''s developer surface includes authentication, API reference, and 25 more developer resources.'
plans:
- name: upscrape-com Plans Pricing
  plan_count: 3
  slug: upscrape-com-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: upscrape-com Rate Limits
  slug: upscrape-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: upscrape-com API Rules
  rule_count: 13
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 1
  slug: upscrape-com-rules
score:
  band: thin
  composite: 38.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.5
  coverage:
    artifact_dirs: 29
    catalog_earned: 68.8
    catalog_earned_first_party: 12.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 59.9
    developer_ergonomics: 24.9
    discoverability: 83.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: upscrape-com Authentication
  slug: upscrape-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: upscrape-com Domain Security
  slug: upscrape-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: upscrape-com Vulnerability Disclosure
  slug: upscrape-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: upscrape-com
tags:
- Company
- Web Scraping
- Data Extraction
- AI Integration
- MCP
website: https://upscrape.com/
---
