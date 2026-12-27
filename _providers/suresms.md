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
  score: 18.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: SureSMS Agentic Access
  operation_count: 7
  slug: suresms-agentic-access
  summary_line: 7 operations · 3 acting
api_count: 1
apis:
- baseURL: https://apiv2.suresms.com/json
  baseurl_source: declared
  description: The Authenticate API from SureSMS — 1 operation(s) for authenticate.
  name: SureSMS Authenticate API
  slug: suresms-authenticate-api
- baseURL: https://apiv2.suresms.com/json
  baseurl_source: declared
  description: The Coverage API from SureSMS — 1 operation(s) for coverage.
  name: SureSMS Coverage API
  slug: suresms-coverage-api
- baseURL: https://apiv2.suresms.com/json
  baseurl_source: declared
  description: The Message API from SureSMS — 2 operation(s) for message.
  name: SureSMS Message API
  slug: suresms-message-api
- baseURL: https://apiv2.suresms.com/json
  baseurl_source: declared
  description: The MessageStatus API from SureSMS — 1 operation(s) for messagestatus.
  name: SureSMS Message Status API
  slug: suresms-messagestatus-api
- baseURL: https://apiv2.suresms.com/json
  baseurl_source: declared
  description: The Price API from SureSMS — 1 operation(s) for price.
  name: SureSMS Price API
  slug: suresms-price-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/suresms/capabilities/suresms-capability-edges.yml
  title: SureSMS Business Capability Map
  type: CapabilityMap
  url: capabilities/suresms-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/suresms/agentic-access/suresms-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/suresms-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/suresms/rules/suresms-rules.yml
  title: ''
  type: Spectral
  url: rules/suresms-rules.yml
- group: design
  href: https://artifacts.apis.io/suresms/vocabulary/suresms-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/suresms-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/suresms/data-model/suresms-data-model.yml
  title: ''
  type: DataModel
  url: data-model/suresms-data-model.yml
- group: design
  href: https://artifacts.apis.io/suresms/errors/suresms-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/suresms-problem-types.yml
- group: design
  href: https://artifacts.apis.io/suresms/conformance/suresms-conformance.yml
  title: ''
  type: Conformance
  url: conformance/suresms-conformance.yml
- group: agent
  href: https://artifacts.apis.io/suresms/llms/suresms-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/suresms-llms.txt
- group: other
  href: https://artifacts.apis.io/suresms/hosts/suresms-hosts.yml
  title: ''
  type: Hosts
  url: hosts/suresms-hosts.yml
- group: other
  href: https://artifacts.apis.io/suresms/vendors/suresms-vendors.yml
  title: ''
  type: Vendors
  url: vendors/suresms-vendors.yml
- group: build
  href: https://artifacts.apis.io/suresms/packages/suresms-packages.yml
  title: ''
  type: SDKs
  url: packages/suresms-packages.yml
- group: build
  href: https://artifacts.apis.io/suresms/packages/suresms-packages.yml
  title: ''
  type: Packages
  url: packages/suresms-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://app.suresms.com/account/signup
- group: auth
  title: ''
  type: Security
  url: https://suresms.com/en/about-suresms/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://suresms.com/es/caracteristicas-2/politica-de-privacidad-y-cookies/
- group: company
  title: ''
  type: Blog
  url: https://suresms.com/dk/ressourcer/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.suresms.com/
- group: docs
  title: ''
  type: APIReference
  url: https://apiv2.suresms.com/json/swagger/ui/index
- group: auth
  href: https://artifacts.apis.io/suresms/scopes/suresms-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/suresms-scopes.yml
- group: auth
  href: https://artifacts.apis.io/suresms/authentication/suresms-authentication.yml
  title: ''
  type: Authentication
  url: authentication/suresms-authentication.yml
- group: auth
  href: https://artifacts.apis.io/suresms/security/suresms-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/suresms-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://suresms.com/
created: '2026-11-16'
description: 'SureSMS is a company surfaced via the API Evangelist harvest backlog (source: new-submission) and added to the network as a stub for full-pipeline profiling.'
image: https://suresms.com/wp-content/uploads/2019/05/cropped-OnlyPhone500-1.png
layout: provider
modified: '2026-11-16'
name: SureSMS
nav: Providers
network: true
overview: 'SureSMS publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Authenticate API, Coverage API, Message API, and 2 more. Tagged areas include SMS Gateway, Communications Platform, Industry Solutions, and Integration Services.


  The SureSMS catalog on APIs.io includes 1 Spectral governance ruleset.


  SureSMS''s developer surface includes signup flow, engineering blog, documentation, API reference, authentication, and 17 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: SureSMS API Rules
  rule_count: 32
  severity_counts:
    error: 25
    hint: 0
    info: 6
    warn: 1
  slug: suresms-rules
scopes:
- name: SureSMS Scopes
  scope_count: 2
  slug: suresms-scopes
  summary_line: 2 scopes · password
score:
  band: thin
  composite: 34.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.23
  coverage:
    artifact_dirs: 22
    catalog_earned: 32.8
    catalog_earned_first_party: 0.0
    catalog_gap: 82.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 46.9
    developer_ergonomics: 37.2
    discoverability: 55.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SureSMS Authentication
  slug: suresms-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: SureSMS Domain Security
  slug: suresms-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: suresms
tags:
- SMS Gateway
- Communications Platform
- Industry Solutions
- Integration Services
website: https://suresms.com/
---
