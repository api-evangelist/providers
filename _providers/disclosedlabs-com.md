---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 22.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Disclosed Labs Agentic Access
  operation_count: 29
  slug: disclosedlabs-com-agentic-access
  summary_line: 29 operations · 4 acting
api_count: 1
apis:
- baseURL: https://www.disclosedlabs.com/api/v1
  baseurl_source: declared
  description: The COAs API from Disclosed Labs — 3 operation(s) for coas.
  name: Disclosed Labs COAs API
  slug: disclosedlabs-com-coas-api
- baseURL: https://www.disclosedlabs.com/api/v1
  baseurl_source: declared
  description: The Labs API from Disclosed Labs — 3 operation(s) for labs.
  name: Disclosed Labs Labs API
  slug: disclosedlabs-com-labs-api
- baseURL: https://www.disclosedlabs.com/api/v1
  baseurl_source: declared
  description: The Meta API from Disclosed Labs — 4 operation(s) for meta.
  name: Disclosed Labs Meta API
  slug: disclosedlabs-com-meta-api
- baseURL: https://www.disclosedlabs.com/api/v1
  baseurl_source: declared
  description: The Peptides API from Disclosed Labs — 9 operation(s) for peptides.
  name: Disclosed Labs Peptides API
  slug: disclosedlabs-com-peptides-api
- baseURL: https://www.disclosedlabs.com/api/v1
  baseurl_source: declared
  description: The Prices API from Disclosed Labs — 2 operation(s) for prices.
  name: Disclosed Labs Prices API
  slug: disclosedlabs-com-prices-api
- baseURL: https://www.disclosedlabs.com/api/v1
  baseurl_source: declared
  description: The Vendors API from Disclosed Labs — 6 operation(s) for vendors.
  name: Disclosed Labs Vendors API
  slug: disclosedlabs-com-vendors-api
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/disclosedlabs-com/agentic-access/disclosedlabs-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/disclosedlabs-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/disclosedlabs-com/plans/disclosedlabs-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/disclosedlabs-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/disclosedlabs-com/rules/disclosedlabs-com-rules.yml
  title: ''
  type: Spectral
  url: rules/disclosedlabs-com-rules.yml
- group: design
  href: https://artifacts.apis.io/disclosedlabs-com/json-ld/disclosedlabs-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/disclosedlabs-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/disclosedlabs-com/vocabulary/disclosedlabs-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/disclosedlabs-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/disclosedlabs-com/data-model/disclosedlabs-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/disclosedlabs-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/disclosedlabs-com/conventions/disclosedlabs-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/disclosedlabs-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/disclosedlabs-com/authentication/disclosedlabs-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/disclosedlabs-com-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://www.disclosedlabs.com/api/v1/status
- group: design
  href: https://artifacts.apis.io/disclosedlabs-com/lifecycle/disclosedlabs-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/disclosedlabs-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/disclosedlabs-com/errors/disclosedlabs-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/disclosedlabs-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/disclosedlabs-com/conformance/disclosedlabs-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/disclosedlabs-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/disclosedlabs-com/llms/disclosedlabs-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/disclosedlabs-com-llms.txt
- group: other
  href: https://artifacts.apis.io/disclosedlabs-com/hosts/disclosedlabs-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/disclosedlabs-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/disclosedlabs-com/vendors/disclosedlabs-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/disclosedlabs-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.disclosedlabs.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.disclosedlabs.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.disclosedlabs.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.disclosedlabs.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://www.disclosedlabs.com/developers/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://www.disclosedlabs.com/developers/reference
- group: auth
  href: https://artifacts.apis.io/disclosedlabs-com/security/disclosedlabs-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/disclosedlabs-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.disclosedlabs.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.disclosedlabs.com/developers
created: '2026-11-24'
description: Disclosed Labs provides a comprehensive, independent platform that aggregates peptide pricing, vendor grades, and FDA regulatory status. It offers searchable data on compounds, licensed providers, research market listings, and detailed FDA compliance information, helping users understand costs, legal considerations, and available clinical data without selling or prescribing any products.
image: https://www.disclosedlabs.com/opengraph-image?8697da4e965ca080
json_schemas:
- name: Coa
  property_count: 53
  slug: disclosedlabs-com-coa
- name: CoaSummary
  property_count: 50
  slug: disclosedlabs-com-coa-summary
- name: Lab
  property_count: 13
  slug: disclosedlabs-com-lab
- name: LotBatch
  property_count: 7
  slug: disclosedlabs-com-lot-batch
- name: Peptide
  property_count: 24
  slug: disclosedlabs-com-peptide
- name: Vendor
  property_count: 15
  slug: disclosedlabs-com-vendor
jsonld:
- class_count: 17
  name: Disclosedlabs Com Context
  property_count: 145
  slug: disclosedlabs-com-context
layout: provider
modified: '2026-11-24'
name: Disclosed Labs
nav: Providers
network: true
overview: 'Disclosed Labs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including COAs API, Labs API, Meta API, and 3 more. Tagged areas include Company, Data, Healthcare, FDA, and Peptides.


  The Disclosed Labs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Disclosed Labs'' developer surface includes authentication, pricing, getting-started guide, API reference, documentation, and 19 more developer resources.'
plans:
- name: Disclosed Labs Plans Pricing
  plan_count: 9
  slug: disclosedlabs-com-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Disclosed Labs API Rules
  rule_count: 49
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 4
  slug: disclosedlabs-com-rules
score:
  band: developing
  composite: 48.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 12.1
      score: 16.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.56
  coverage:
    artifact_dirs: 22
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 66.5
    developer_ergonomics: 39.5
    discoverability: 73.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Disclosed Labs Authentication
  slug: disclosedlabs-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Disclosed Labs Domain Security
  slug: disclosedlabs-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: disclosedlabs-com
tags:
- Company
- Data
- Healthcare
- FDA
- Peptides
website: https://www.disclosedlabs.com
---
