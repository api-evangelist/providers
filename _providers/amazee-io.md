---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: amazee.io Agentic Access
  operation_count: 10
  slug: amazee-io-agentic-access
  summary_line: 10 operations · 5 acting
api_count: 2
apis:
- description: GraphQL API for managing Lagoon projects, environments, deployments and users on the amazee.io platform; authenticated with a JWT from `lagoon get token`.
  name: amazee.io Lagoon GraphQL API
  slug: lagoon-graphql-api
- description: OpenAI-compatible, region-pinned LLM endpoint (https://llm.[region].amazee.ai/v1) used with keys from the my.amazee.io portal.
  name: amazee.ai LLM Gateway
  slug: llm-gateway
- baseURL: https://api.amazee.ai
  baseurl_source: declared
  description: The auth API from amazee.io — 7 operation(s) for auth.
  name: amazee.io Auth API
  slug: amazee-io-auth-api
- baseURL: https://api.amazee.ai
  baseurl_source: declared
  description: The Health API from amazee.io — 1 operation(s) for health.
  name: amazee.io Health API
  slug: amazee-io-health-api
- baseURL: https://api.amazee.ai
  baseurl_source: declared
  description: The public API from amazee.io — 1 operation(s) for public.
  name: amazee.io Public API
  slug: amazee-io-public-api
- baseURL: https://api.amazee.ai
  baseurl_source: declared
  description: The system API from amazee.io — 1 operation(s) for system.
  name: amazee.io System API
  slug: amazee-io-system-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/amazee-io/capabilities/amazee-io-capability-edges.yml
  title: amazee.io Business Capability Map
  type: CapabilityMap
  url: capabilities/amazee-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/amazee-io/agentic-access/amazee-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazee-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/amazee-io/plans/amazee-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazee-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/amazee-io/rules/amazee-io-rules.yml
  title: ''
  type: Spectral
  url: rules/amazee-io-rules.yml
- group: design
  href: https://artifacts.apis.io/amazee-io/json-ld/amazee-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazee-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazee-io/vocabulary/amazee-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazee-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazee-io/data-model/amazee-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazee-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazee-io/cli/amazee-io-cli.yml
  title: ''
  type: CLI
  url: cli/amazee-io-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.amazee.io/
- group: auth
  href: https://artifacts.apis.io/amazee-io/security/amazee-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/amazee-io-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/amazee-io/errors/amazee-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazee-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazee-io/conformance/amazee-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazee-io-conformance.yml
- group: auth
  href: https://artifacts.apis.io/amazee-io/well-known/amazee-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazee-io-security.txt
- group: auth
  href: https://artifacts.apis.io/amazee-io/well-known/amazee-io-amazee-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazee-io-amazee-security.txt
- group: agent
  href: https://artifacts.apis.io/amazee-io/well-known/amazee-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazee-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazee-io/hosts/amazee-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazee-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazee-io/vendors/amazee-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazee-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazee-io/packages/amazee-io-packages.yml
  title: ''
  type: SDKs
  url: packages/amazee-io-packages.yml
- group: build
  href: https://artifacts.apis.io/amazee-io/packages/amazee-io-packages.yml
  title: ''
  type: Packages
  url: packages/amazee-io-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.amazee.io/news
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.amazee.io/getting-started/get-in-touch/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.amazee.io/lagoon-documentation/releases/2.10.0/
- group: auth
  href: https://artifacts.apis.io/amazee-io/authentication/amazee-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazee-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/amazee-io/security/amazee-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazee-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazee-io/security/amazee-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazee-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazee-io/security/amazee-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazee-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://amazee.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.amazee.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.amazee.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.amazee.io/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.amazee.io/blog/page/1/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/amazeeio
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/uselagoon
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.amazee.io/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://support.amazee.io/
- group: start
  title: ''
  type: Login
  url: https://dashboard.amazeeio.cloud/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.amazee.io/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.amazee.io/
created: '2026-11-24'
description: amazee.io is a Swiss-founded open source application delivery and managed hosting company (part of Mirantis) behind Lagoon, the Kubernetes-based application delivery platform for Drupal and other web workloads. Customers manage projects and environments through the Lagoon GraphQL API (api.amazeeio.cloud) and Lagoon CLI, and its amazee.ai brand runs a private, region-pinned OpenAI-compatible LLM gateway.
json_schemas:
- name: Body_sign_in_auth_sign_in_post
  property_count: 2
  slug: amazee-io-body-sign-in-auth-sign-in-post
- name: Body_validate_email_auth_validate_email_post
  property_count: 2
  slug: amazee-io-body-validate-email-auth-validate-email-post
- name: PublicRegionModels
  property_count: 3
  slug: amazee-io-public-region-models
- name: TrialAccessResponse
  property_count: 5
  slug: amazee-io-trial-access-response
- name: UserCreate
  property_count: 5
  slug: amazee-io-user-create
- name: User
  property_count: 8
  slug: amazee-io-user
jsonld:
- class_count: 16
  name: Amazee Io Context
  property_count: 66
  slug: amazee-io-context
layout: provider
modified: '2026-11-24'
name: amazee.io
nav: Providers
network: true
overview: 'amazee.io publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Auth API, Health API, Public API, and 3 more. Tagged areas include Company, Hosting, Kubernetes, Drupal, and Open Source.


  The amazee.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  amazee.io''s developer surface includes CLI, getting-started guide, changelog, authentication, documentation, pricing, engineering blog, and 31 more developer resources.'
plans:
- name: amazee.io Plans Pricing
  plan_count: 2
  slug: amazee-io-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: amazee.io API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: amazee-io-rules
score:
  band: strong
  composite: 56.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.68
      facet: regulatory
      mean: 15.1
      score: 33.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.12
  coverage:
    artifact_dirs: 24
    catalog_earned: 68.8
    catalog_earned_first_party: 8.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 66.8
    developer_ergonomics: 51.2
    discoverability: 75.0
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/amazee-io/amazee-io-2026-12-08T192100.png
security:
- kind: authentication
  name: amazee.io Authentication
  slug: amazee-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: amazee.io Domain Security
  slug: amazee-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: amazee.io Vulnerability Disclosure
  slug: amazee-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: amazee.io Trust Center
  slug: amazee-io-trust-center
  summary_line: SOC 2, ISO 27001, GDPR, CSA STAR
slug: amazee-io
tags:
- Company
- Hosting
- Kubernetes
- Drupal
- Open Source
- Platform-as-a-Service
- AI Gateway
- GraphQL
website: https://amazee.io/
---
