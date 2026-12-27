---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  - '{''url'': ''https://www.vagrantup.com/'', ''status'': 308, ''note'': ''declared website redirects to https://developer.hashicorp.com/vagrant — a different registrable domain (vagrantup.com -> hashicorp.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: true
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 1
  name: Vagrant Agentic Access
  operation_count: 33
  slug: vagrant-agentic-access
  summary_line: 33 operations · 20 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: An official Ruby library that wraps the Vagrant Cloud API, providing a convenient interface for managing boxes, versions, and providers programmatically.
  name: Vagrant Cloud Ruby Client
  slug: vagrant-cloud-ruby-client
- description: The Vagrant Plugin SDK enables developers to build plugins that extend Vagrant with custom commands, providers, provisioners, guests, and host capabilities using Go or Ruby.
  name: Vagrant Plugin SDK
  slug: vagrant-plugin-sdk
- baseURL: https://app.vagrantup.com/api/v2
  baseurl_source: declared
  description: Endpoints for creating, reading, updating, and deleting Vagrant boxes in the Vagrant Cloud registry.
  name: Vagrant Boxes API
  slug: vagrant-boxes-api
- baseURL: https://app.vagrantup.com/api/v2
  baseurl_source: declared
  description: Endpoints for managing providers within a box version, including creating providers and uploading box files.
  name: Vagrant Providers API
  slug: vagrant-providers-api
- baseURL: https://api.cloud.hashicorp.com
  baseurl_source: contract
  description: Endpoints for managing Vagrant box registries. A registry is a namespace that holds boxes and forms the first segment of a box tag such as hashicorp in hashicorp/vagrant.
  name: Vagrant Registries API
  slug: vagrant-registries-api
- baseURL: https://app.vagrantup.com/api/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Endpoints for searching the public Vagrant box catalog by query, provider, and other filters.
  name: Vagrant Search API
  slug: vagrant-search-api
- baseURL: https://app.vagrantup.com/api/v2
  baseurl_source: declared
  description: Endpoints for managing versions of a Vagrant box, including creating new versions and releasing them for consumption.
  name: Vagrant Versions API
  slug: vagrant-versions-api
artifact_total: 32
collections:
- collection_type: postman
  name: Vagrant Cloud Boxes API
  slug: postman-vagrant-boxes-api
- collection_type: postman
  name: Vagrant Cloud Boxes Providers API
  slug: postman-vagrant-providers-api
- collection_type: postman
  name: Vagrant Cloud Boxes Registries API
  slug: postman-vagrant-registries-api
- collection_type: postman
  name: Vagrant Cloud Boxes Search API
  slug: postman-vagrant-search-api
- collection_type: postman
  name: Vagrant Cloud Boxes Versions API
  slug: postman-vagrant-versions-api
- collection_type: open
  name: Vagrant Cloud Boxes API
  slug: open-vagrant-boxes-api
- collection_type: open
  name: Vagrant Cloud API
  slug: open-vagrant-cloud-api
- collection_type: open
  name: HCP Vagrant Box Registry API
  slug: open-vagrant-hcp-vagrant-box-registry
- collection_type: open
  name: Vagrant Cloud Boxes Providers API
  slug: open-vagrant-providers-api
- collection_type: open
  name: Vagrant Cloud Boxes Registries API
  slug: open-vagrant-registries-api
- collection_type: open
  name: Vagrant Cloud Boxes Search API
  slug: open-vagrant-search-api
- collection_type: open
  name: Vagrant Cloud Boxes Versions API
  slug: open-vagrant-versions-api
common:
- group: commercial
  href: https://artifacts.apis.io/vagrant/plans/vagrant-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vagrant-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vagrant/rate-limits/vagrant-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vagrant-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vagrant/finops/vagrant-finops.yml
  title: ''
  type: FinOps
  url: finops/vagrant-finops.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/vagrant/overview
- group: agent
  href: https://artifacts.apis.io/vagrant/agentic-access/vagrant-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vagrant-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/vagrant/security/vagrant-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vagrant-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/vagrant/authentication/vagrant-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vagrant-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://developer.hashicorp.com/vagrant
- group: docs
  title: ''
  type: Documentation
  url: https://developer.hashicorp.com/vagrant/docs
- group: company
  title: ''
  type: Website
  url: https://www.vagrantup.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hashicorp.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hashicorp.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://support.hashicorp.com/
- group: company
  title: ''
  type: Blog
  url: https://www.hashicorp.com/blog
- group: start
  title: ''
  type: Login
  url: https://app.vagrantup.com/session/new
- group: build
  title: ''
  type: GitHub
  url: https://github.com/hashicorp/vagrant
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/vagrant/refs/heads/main/json-schema/vagrant-box-schema.json
- group: design
  title: ''
  type: JSONLD
  url: https://raw.githubusercontent.com/api-evangelist/vagrant/refs/heads/main/json-ld/vagrant-context.jsonld
- group: design
  title: ''
  type: SpectralRules
  url: https://raw.githubusercontent.com/api-evangelist/vagrant/refs/heads/main/rules/vagrant-rules.yml
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/vagrant/refs/heads/main/vocabulary/vagrant-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/vagrant/terms/vagrant-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vagrant-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vagrant/privacy/vagrant-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vagrant-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vagrant/eligibility/vagrant-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vagrant-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/vagrant/data-license/vagrant-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vagrant-data-license.yml
created: '2026-03-20'
description: Vagrant, by HashiCorp, is a tool for building and managing virtualized development environments. Their developer platform provides APIs and SDKs for interacting with Vagrant Cloud and the HCP Vagrant Box Registry, enabling automation of box lifecycle management, plugin development, and integration with CI/CD pipelines.
examples:
- key_count: 2
  name: Vagrant Create Box Example
  slug: vagrant-create-box-example
- key_count: 2
  name: Vagrant List Boxes Example
  slug: vagrant-list-boxes-example
finops:
- has_sources: false
  method: generated
  name: Vagrant Finops
  primary_unit: request
  service_category: API
  slug: vagrant-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vagrant.png
json_schemas:
- name: Vagrant Box
  property_count: 11
  slug: vagrant-box
json_structures:
- name: Vagrant Box Structure
  property_count: 0
  slug: vagrant-box-structure
jsonld:
- class_count: 0
  name: Vagrant Context
  property_count: 4
  slug: vagrant-context
layout: provider
modified: '2026-05-19'
name: Vagrant
nav: Providers
network: true
overview: 'Vagrant publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Boxes API, Providers API, Registries API, and 4 more. Tagged areas include DevOps, Virtualization, Developer Environments, Box, and Cloud.


  The Vagrant catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Vagrant''s developer surface includes authentication, developer portal, documentation, support, engineering blog, GitHub presence, and 18 more developer resources.'
plans:
- name: Vagrant Plans Pricing
  plan_count: 3
  slug: vagrant-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 5
  name: Vagrant Rate Limits
  slug: vagrant-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Vagrant — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: vagrant-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Vagrant API Rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 1
    info: 0
    warn: 5
  slug: vagrant-rules
score:
  band: developing
  composite: 39.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.76
  coverage:
    artifact_dirs: 23
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 13.6
    contract_quality: 62.8
    developer_ergonomics: 39.5
    discoverability: 57.1
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vagrant/vagrant-2026-06-20T200805.png
security:
- kind: authentication
  name: Vagrant Authentication
  slug: vagrant-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Vagrant Domain Security
  slug: vagrant-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vagrant
tags:
- DevOps
- Virtualization
- Developer Environments
- Box
- Cloud
- HashiCorp
- Infrastructure
website: https://www.vagrantup.com/
---
