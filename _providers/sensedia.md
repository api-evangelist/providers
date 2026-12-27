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
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: signal
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Sensedia API platform providing integration solutions.
  name: Sensedia API Platform
  slug: sensedia-api-platform
- baseURL: https://api.banco.com.br/open-banking/accounts/v1
  baseurl_source: declared
  description: Operações para listagem das informações da Conta do Cliente
  name: Sensedia Accounts API
  slug: sensedia-accounts-api
- baseURL: https://api.banco.com.br/open-banking/accounts/v1
  baseurl_source: declared
  description: The Health API from Sensedia — 1 operation(s) for health.
  name: Sensedia Health API
  slug: sensedia-health-api
- baseURL: https://api.banco.com.br/open-banking/accounts/v1
  baseurl_source: declared
  description: The Sensedia API API from Sensedia — 1 operation(s) for sensedia api.
  name: Sensedia Sensedia API
  slug: sensedia-sensedia-api-api
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/sensedia/errors/sensedia-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sensedia-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sensedia/rules/sensedia-rules.yml
  title: ''
  type: Spectral
  url: rules/sensedia-rules.yml
- group: design
  href: https://artifacts.apis.io/sensedia/json-ld/sensedia-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sensedia-context.jsonld
- group: design
  href: https://artifacts.apis.io/sensedia/vocabulary/sensedia-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sensedia-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sensedia/data-model/sensedia-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sensedia-data-model.yml
- group: operate
  href: https://artifacts.apis.io/sensedia/changelog/sensedia-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sensedia-changelog.yml
- group: design
  href: https://artifacts.apis.io/sensedia/conformance/sensedia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sensedia-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sensedia/llms/sensedia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sensedia-llms.txt
- group: other
  href: https://artifacts.apis.io/sensedia/hosts/sensedia-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sensedia-hosts.yml
- group: other
  href: https://artifacts.apis.io/sensedia/vendors/sensedia-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sensedia-vendors.yml
- group: build
  href: https://artifacts.apis.io/sensedia/packages/sensedia-packages.yml
  title: ''
  type: SDKs
  url: packages/sensedia-packages.yml
- group: build
  href: https://artifacts.apis.io/sensedia/packages/sensedia-packages.yml
  title: ''
  type: Packages
  url: packages/sensedia-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Sensedia
- group: auth
  href: https://artifacts.apis.io/sensedia/security/sensedia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sensedia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sensedia.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://partnerportal.sensedia.com/
- group: company
  title: ''
  type: Blog
  url: https://www.sensedia.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://www.sensedia.com/resources
- group: operate
  title: ''
  type: Support
  url: https://www.sensedia.com/service/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sensedia.com/privacy-policy
- group: other
  href: https://artifacts.apis.io/sensedia/privacy/sensedia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sensedia-privacy-policy.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://content.sensedia.com/mcp
  reason: no-developer-program
  state: none
created: '2026-10-03'
description: Sensedia provides API management and integration solutions, helping enterprises design, secure, and scale APIs. Their platform supports multi‑gateway environments, AI adoption roadmaps, and digital experience enablement. Sensedia serves industries such as healthcare, finance, insurance, and e‑commerce, offering products like API Governance, AI Gateway, Open Banking, and Events Hub. With over 15 years of expertise, they focus on secure, autonomous agent operations and modernizing legacy systems.
json_schemas:
- name: PostV1V1IdResponse
  property_count: 5
  slug: sensedia-post-v1-v1-id-response
jsonld:
- class_count: 19
  name: Sensedia Context
  property_count: 47
  slug: sensedia-context
layout: provider
modified: '2026-10-03'
name: Sensedia
nav: Providers
network: true
overview: 'Sensedia publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Accounts API, Health API, Sensedia API, and 1 more. Tagged areas include Company, API Management, Integration, Enterprise, and Artificial Intelligence.


  The Sensedia catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sensedia''s developer surface includes changelog, engineering blog, documentation, support, and 17 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Sensedia API Rules
  rule_count: 17
  severity_counts:
    error: 15
    hint: 0
    info: 1
    warn: 1
  slug: sensedia-rules
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.05
  coverage:
    artifact_dirs: 22
    catalog_earned: 52.2
    catalog_earned_first_party: 0.0
    catalog_gap: 62.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 32.6
    discoverability: 60.7
    operational_transparency: 19.0
  previous_composite: 25.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 3
      marker_coverage: 75.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sensedia/sensedia-2026-10-11T125711.png
security:
- kind: domain-security
  name: Sensedia Domain Security
  slug: sensedia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sensedia
tags:
- Company
- API Management
- Integration
- Enterprise
- Artificial Intelligence
website: https://www.sensedia.com
---
