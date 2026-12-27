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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Programmatic access to SearchIn unified OSINT search across multiple providers.
  name: OSINTverse API
  slug: osintverse-api
- baseURL: https://apiv1.osintverse.com
  baseurl_source: declared
  description: Programmatic access to **SearchIn** — unified OSINT search across LeakRadar, OSINT Industries, Shodan, Facecheck.id, Picarta.ai, Whoxy, and more.
  name: OSINTverse API API
  slug: osintverse-api-api
artifact_total: 15
common:
- group: commercial
  href: https://artifacts.apis.io/osintverse-com/plans/osintverse-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/osintverse-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/osintverse-com/rules/osintverse-com-rules.yml
  title: ''
  type: Spectral
  url: rules/osintverse-com-rules.yml
- group: design
  href: https://artifacts.apis.io/osintverse-com/json-ld/osintverse-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/osintverse-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/osintverse-com/vocabulary/osintverse-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/osintverse-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/osintverse-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/osintverse-com/data-model/osintverse-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/osintverse-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/osintverse-com/conventions/osintverse-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/osintverse-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/osintverse-com/conventions/osintverse-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/osintverse-com-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://osintverse.com/terms
- group: auth
  href: https://artifacts.apis.io/osintverse-com/authentication/osintverse-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/osintverse-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/osintverse-com/errors/osintverse-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/osintverse-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/osintverse-com/conformance/osintverse-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/osintverse-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/osintverse-com/llms/osintverse-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/osintverse-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/osintverse-com/well-known/osintverse-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/osintverse-com-security.txt
- group: agent
  href: https://artifacts.apis.io/osintverse-com/well-known/osintverse-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/osintverse-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/osintverse-com/hosts/osintverse-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/osintverse-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://osintverse.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://osintverse.com/privacy
- group: other
  title: ''
  type: Leadership
  url: https://osintverse.com/searchin/team
- group: start
  title: ''
  type: Login
  url: https://osintverse.com/login
- group: auth
  href: https://artifacts.apis.io/osintverse-com/security/osintverse-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/osintverse-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/osintverse-com/security/osintverse-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/osintverse-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://osintverse.com/
- group: docs
  title: ''
  type: Documentation
  url: https://osintverse.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://osintverse.com/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://osintverse.com/docs/quick-start
- group: commercial
  title: ''
  type: Pricing
  url: https://osintverse.com/pricing
created: '2026-11-20'
description: OSINTverse is an OSINT investigation platform that provides a unified search, case mapping, and automation tools for security teams, journalists, law enforcement, corporate risk analysts, and private investigators. It offers pay‑per‑lookup pricing, a free starter account, and integrates 17 data sources such as breach databases, domain WHOIS, and cryptocurrency trackers. Users can create and share investigations, automate workflows via an API or MCP, and access community resources and tutorials.
image: https://osintverse.com/opengraph-image
json_schemas:
- name: ProviderCatalogItem
  property_count: 7
  slug: osintverse-com-provider-catalog-item
- name: SearchBulkCreateRequest
  property_count: 6
  slug: osintverse-com-search-bulk-create-request
- name: SearchCreateRequest
  property_count: 6
  slug: osintverse-com-search-create-request
- name: SearchQuoteRequest
  property_count: 4
  slug: osintverse-com-search-quote-request
- name: SearchQuoteResponse
  property_count: 11
  slug: osintverse-com-search-quote-response
- name: SearchResponse
  property_count: 13
  slug: osintverse-com-search-response
jsonld:
- class_count: 13
  name: Osintverse Com Context
  property_count: 51
  slug: osintverse-com-context
layout: provider
modified: '2026-11-20'
name: OSINTverse
nav: Providers
network: true
overview: 'OSINTverse publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include OSINT, Security, Investigations, Automation, and Data.


  The OSINTverse catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OSINTverse''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, and 22 more developer resources.'
plans:
- name: OSINTverse Plans Pricing
  plan_count: 1
  slug: osintverse-com-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: OSINTverse API Rules
  rule_count: 67
  severity_counts:
    error: 61
    hint: 0
    info: 5
    warn: 1
  slug: osintverse-com-rules
score:
  band: developing
  composite: 48.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.08
  coverage:
    artifact_dirs: 20
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 41.3
    discoverability: 85.7
    operational_transparency: 9.5
  previous_composite: 48.1
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: OSINTverse Authentication
  slug: osintverse-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: OSINTverse Domain Security
  slug: osintverse-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: OSINTverse Vulnerability Disclosure
  slug: osintverse-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: search
  slug: osintverse-com-search-skill
  url: https://artifacts.apis.io/osintverse-com/skills/osintverse-com-search-skill.md
slug: osintverse-com
tags:
- OSINT
- Security
- Investigations
- Automation
- Data
website: https://osintverse.com/
---
