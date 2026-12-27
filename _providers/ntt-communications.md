---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    agent_skills: false
    agentic_access: false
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
  score: 15.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API catalog for NTT DOCOMO BUSINESS services
  name: NTT DOCOMO BUSINESS
  slug: ntt-docomo-business
- baseURL: https://api.ntt.com
  baseurl_source: declared
  description: NTT Communications API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-30); not the provider's own document.
  name: NTT Communications API
  slug: ntt-communications-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/ntt-communications/capabilities/ntt-communications-capability-edges.yml
  title: NTT Communications Business Capability Map
  type: CapabilityMap
  url: capabilities/ntt-communications-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/ntt-communications/rules/ntt-communications-rules.yml
  title: ''
  type: Spectral
  url: rules/ntt-communications-rules.yml
- group: design
  href: https://artifacts.apis.io/ntt-communications/json-ld/ntt-communications-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ntt-communications-context.jsonld
- group: design
  href: https://artifacts.apis.io/ntt-communications/vocabulary/ntt-communications-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ntt-communications-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ntt-communications/data-model/ntt-communications-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ntt-communications-data-model.yml
- group: auth
  href: https://artifacts.apis.io/ntt-communications/authentication/ntt-communications-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ntt-communications-authentication.yml
- group: design
  href: https://artifacts.apis.io/ntt-communications/conformance/ntt-communications-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ntt-communications-conformance.yml
- group: other
  href: https://artifacts.apis.io/ntt-communications/hosts/ntt-communications-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ntt-communications-hosts.yml
- group: other
  href: https://artifacts.apis.io/ntt-communications/vendors/ntt-communications-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ntt-communications-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.ntt.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://support.ntt.com/
- group: auth
  title: ''
  type: Security
  url: https://www.ntt.com/business/services/security/security-management/ssd.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ntt.com/about-us/hp/privacy.html
- group: company
  title: ''
  type: Newsroom
  url: https://www.ntt.com/about-us/press-releases/news/article/2026/1127.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nttcom/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.ntt.com/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://developer.ntt.com/
- group: auth
  href: https://artifacts.apis.io/ntt-communications/scopes/ntt-communications-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ntt-communications-scopes.yml
- group: auth
  href: https://artifacts.apis.io/ntt-communications/security/ntt-communications-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ntt-communications-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ntt.com
created: '2026-11-30'
description: NTT Communications, a subsidiary of Nippon Telegraph and Telephone Corporation, provides global ICT services including network, cloud, data center, and security solutions. It serves enterprises worldwide with a focus on digital transformation, connectivity, and managed services, leveraging its extensive infrastructure and expertise across Asia, Europe, and the Americas.
image: https://www.ntt.com/content/dam/nttcom/hq/cmn/img/logo-ogp-1200-630_w.png
json_schemas:
- name: DeleteV1IamRolesRoleidResponse
  property_count: 6
  slug: ntt-communications-delete-v1-iam-roles-roleid-response
- name: GetV1IamRolesResponse
  property_count: 6
  slug: ntt-communications-get-v1-iam-roles-response
- name: GetV1IamRolesRoleidResponse
  property_count: 6
  slug: ntt-communications-get-v1-iam-roles-roleid-response
- name: PostV1IamRolesResponse
  property_count: 6
  slug: ntt-communications-post-v1-iam-roles-response
- name: PostV1UnoAlarmVpngroupidContractidRequest
  property_count: 25
  slug: ntt-communications-post-v1-uno-alarm-vpngroupid-contractid-request
- name: PutV1IamRolesRoleidResponse
  property_count: 6
  slug: ntt-communications-put-v1-iam-roles-roleid-response
jsonld:
- class_count: 43
  name: Ntt Communications Context
  property_count: 68
  slug: ntt-communications-context
layout: provider
modified: '2026-11-30'
name: NTT Communications
nav: Providers
network: true
overview: 'NTT Communications is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Telecommunications, Cloud, Data Center, and Security.


  The NTT Communications catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  NTT Communications'' developer surface includes authentication, support, getting-started guide, documentation, and 16 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: NTT Communications API Rules
  rule_count: 50
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 3
  slug: ntt-communications-rules
scopes:
- name: NTT Communications Scopes
  scope_count: 2
  slug: ntt-communications-scopes
  summary_line: 2 scopes · clientCredentials
score:
  band: thin
  composite: 30.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.4
      facet: regulatory
      mean: 20.4
      score: 29.7
      weight: 0.15
    base: 28.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.15
  coverage:
    artifact_dirs: 17
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 37.2
    discoverability: 58.9
    operational_transparency: 14.3
  previous_composite: 30.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 29.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: NTT Communications Authentication
  slug: ntt-communications-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: NTT Communications Domain Security
  slug: ntt-communications-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ntt-communications
tags:
- Company
- Telecommunications
- Cloud
- Data Center
- Security
- Enterprise
website: https://www.ntt.com
---
