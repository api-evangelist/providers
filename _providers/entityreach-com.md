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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API providing company data and corporate group relationships.
  name: EntityReach API
  slug: entityreach-api
- baseURL: https://entityreach.com/api/v1
  baseurl_source: declared
  description: Four company-data endpoints available to workspaces with activated API access. Owner-created companies:read Bearer keys. Each successful request, including an empty search, consumes one agreed monthly
  name: EntityReach API API
  slug: entityreach-api-api
artifact_total: 13
common:
- group: design
  href: https://artifacts.apis.io/entityreach-com/rules/entityreach-com-rules.yml
  title: ''
  type: Spectral
  url: rules/entityreach-com-rules.yml
- group: design
  href: https://artifacts.apis.io/entityreach-com/json-ld/entityreach-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/entityreach-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/entityreach-com/vocabulary/entityreach-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/entityreach-com-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/entityreach-com/plans/entityreach-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/entityreach-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/entityreach-com/data-model/entityreach-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/entityreach-com-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://entityreach.com/security
- group: design
  href: https://artifacts.apis.io/entityreach-com/errors/entityreach-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/entityreach-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/entityreach-com/conformance/entityreach-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/entityreach-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/entityreach-com/llms/entityreach-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/entityreach-com-llms.txt
- group: other
  href: https://artifacts.apis.io/entityreach-com/hosts/entityreach-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/entityreach-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/entityreach-com/vendors/entityreach-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/entityreach-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://entityreach.com/security
- group: auth
  href: https://artifacts.apis.io/entityreach-com/security/entityreach-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/entityreach-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/entityreach-com/security/entityreach-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/entityreach-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/entityreach-com/security/entityreach-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/entityreach-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://entityreach.com/
- group: docs
  title: ''
  type: Documentation
  url: https://entityreach.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://entityreach.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://entityreach.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://entityreach.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://entityreach.com/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://entityreach.com/api/mcp
  - status: 200
    url: https://entityreach.com/
  reason: partner-login
  state: gated
created: '2026-11-06'
description: EntityReach provides an account‑intelligence platform that helps enterprise sales and account teams discover corporate group relationships, subsidiaries, and sister entities. By aggregating public company data, it enables users to identify expansion opportunities, map account hierarchies, and enrich prospecting with verified group links and data coverage. The service offers a REST API, MCP integration, and a web UI for exploring corporate structures, pricing, and data sources.
image: https://entityreach.com/og.png
json_schemas:
- name: ContactDiscovery
  property_count: 6
  slug: entityreach-com-contact-discovery
- name: Group
  property_count: 0
  slug: entityreach-com-group
- name: Profile
  property_count: 6
  slug: entityreach-com-profile
- name: SearchMatch
  property_count: 8
  slug: entityreach-com-search-match
- name: Usage
  property_count: 3
  slug: entityreach-com-usage
jsonld:
- class_count: 8
  name: Entityreach Com Context
  property_count: 29
  slug: entityreach-com-context
layout: provider
modified: '2026-11-06'
name: EntityReach
nav: Providers
network: true
overview: 'EntityReach publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Company, Software-as-a-Service, Sales, Account Intelligence, and Data.


  The EntityReach catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  EntityReach''s developer surface includes documentation, pricing, engineering blog, and 18 more developer resources.'
plans:
- name: EntityReach Plans Pricing
  plan_count: 3
  slug: entityreach-com-plans-pricing
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: EntityReach API Rules
  rule_count: 47
  severity_counts:
    error: 43
    hint: 0
    info: 3
    warn: 1
  slug: entityreach-com-rules
score:
  band: developing
  composite: 45.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    base: 42.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.22
  coverage:
    artifact_dirs: 20
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 60.3
    developer_ergonomics: 11.6
    discoverability: 73.2
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.2
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: EntityReach Domain Security
  slug: entityreach-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: EntityReach Vulnerability Disclosure
  slug: entityreach-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: EntityReach Trust Center
  slug: entityreach-com-trust-center
  summary_line: ISO 27001
slug: entityreach-com
tags:
- Company
- Software-as-a-Service
- Sales
- Account Intelligence
- Data
website: https://entityreach.com/
---
