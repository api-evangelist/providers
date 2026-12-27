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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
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
    openapi_examples: false
    operation_distinctiveness: distinct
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
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 1
  name: Landeed Agentic Access
  operation_count: 24
  slug: landeed-agentic-access
  summary_line: 24 operations · 10 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.landeed.com/api/v1/developer
  baseurl_source: declared
  description: API for developers to access Landeed services such as product catalog and identity verification.
  name: Landeed Developer API
  slug: landeed-developer-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/landeed/agentic-access/landeed-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/landeed-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/landeed/rules/landeed-rules.yml
  title: ''
  type: Spectral
  url: rules/landeed-rules.yml
- group: design
  href: https://artifacts.apis.io/landeed/json-ld/landeed-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/landeed-context.jsonld
- group: design
  href: https://artifacts.apis.io/landeed/vocabulary/landeed-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/landeed-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/landeed/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/landeed/data-model/landeed-data-model.yml
  title: ''
  type: DataModel
  url: data-model/landeed-data-model.yml
- group: design
  href: https://artifacts.apis.io/landeed/errors/landeed-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/landeed-problem-types.yml
- group: design
  href: https://artifacts.apis.io/landeed/conformance/landeed-conformance.yml
  title: ''
  type: Conformance
  url: conformance/landeed-conformance.yml
- group: other
  href: https://artifacts.apis.io/landeed/hosts/landeed-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/landeed-hosts.yml
- group: other
  href: https://artifacts.apis.io/landeed/vendors/landeed-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/landeed-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.landeed.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.landeed.com/newsroom
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.landeed.com/category/developers
- group: company
  title: ''
  type: Blog
  url: https://www.landeed.com/blog
- group: auth
  href: https://artifacts.apis.io/landeed/authentication/landeed-authentication.yml
  title: ''
  type: Authentication
  url: authentication/landeed-authentication.yml
- group: auth
  href: https://artifacts.apis.io/landeed/security/landeed-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/landeed-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.landeed.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.landeed.com/products/api-mcp
- group: docs
  title: ''
  type: APIReference
  url: https://www.landeed.com/products/api-mcp
created: '2026-12-20'
description: Landeed is an Indian technology company focused on making identity and money computable, particularly for the property sector, which holds the country’s largest store of wealth. The platform aims to digitize property ownership and financial data, enabling new services and efficiencies in real‑estate, finance, and government processes. Landeed provides APIs for identity verification, asset valuation, and transaction processing, targeting developers building fintech and proptech solutions.
image: https://www.landeed.com/og/home.png
json_schemas:
- name: DocumentRequestRequest
  property_count: 6
  slug: landeed-document-request-request
- name: DocumentRequest
  property_count: 12
  slug: landeed-document-request
- name: NeedsChoice
  property_count: 8
  slug: landeed-needs-choice
- name: PricedProduct
  property_count: 14
  slug: landeed-priced-product
- name: Resolved
  property_count: 12
  slug: landeed-resolved
- name: SignupRequest
  property_count: 10
  slug: landeed-signup-request
jsonld:
- class_count: 80
  name: Landeed Context
  property_count: 191
  slug: landeed-context
layout: provider
modified: '2026-12-20'
name: Landeed
nav: Providers
network: true
overview: 'Landeed is listed with 1 API on the [APIs.io](https://apis.io/) network: Developer API. Tagged areas include Fintech, PropTech, Identity, Real Estate, and India.


  The Landeed catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Landeed''s developer surface includes engineering blog, authentication, documentation, API reference, and 15 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Landeed API Rules
  rule_count: 44
  severity_counts:
    error: 37
    hint: 0
    info: 2
    warn: 5
  slug: landeed-rules
score:
  band: thin
  composite: 35.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.64
      facet: regulatory
      mean: 15.1
      score: 19.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.53
  coverage:
    artifact_dirs: 20
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 64.8
    developer_ergonomics: 41.3
    discoverability: 67.9
    operational_transparency: 0.0
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Landeed Authentication
  slug: landeed-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Landeed Domain Security
  slug: landeed-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: landeed-create-account-add-key
  slug: landeed-create-account-add-key
  url: https://artifacts.apis.io/landeed/skills/landeed-create-account-add-key.md
- name: landeed-create-document-request
  slug: landeed-create-document-request
  url: https://artifacts.apis.io/landeed/skills/landeed-create-document-request.md
slug: landeed
tags:
- Fintech
- PropTech
- Identity
- Real Estate
- India
website: https://www.landeed.com/
---
