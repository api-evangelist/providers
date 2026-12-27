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
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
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
  score: 24.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for managing GoLinks short links, authentication, and analytics.
  name: GoLinks API
  slug: golinks-api-2
- baseURL: https://api.golinks.io
  baseurl_source: declared
  description: GoLinks API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-02); not the provider's own document.
  name: GoLinks API
  slug: golinks-api
artifact_total: 15
common:
- group: commercial
  href: https://artifacts.apis.io/golinks/plans/golinks-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/golinks-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/golinks/rules/golinks-rules.yml
  title: ''
  type: Spectral
  url: rules/golinks-rules.yml
- group: design
  href: https://artifacts.apis.io/golinks/json-ld/golinks-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/golinks-context.jsonld
- group: design
  href: https://artifacts.apis.io/golinks/vocabulary/golinks-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/golinks-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/golinks/data-model/golinks-data-model.yml
  title: ''
  type: DataModel
  url: data-model/golinks-data-model.yml
- group: auth
  href: https://artifacts.apis.io/golinks/security/golinks-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/golinks-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/golinks/authentication/golinks-authentication.yml
  title: ''
  type: Authentication
  url: authentication/golinks-authentication.yml
- group: design
  href: https://artifacts.apis.io/golinks/conformance/golinks-conformance.yml
  title: ''
  type: Conformance
  url: conformance/golinks-conformance.yml
- group: agent
  href: https://artifacts.apis.io/golinks/llms/golinks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/golinks-llms.txt
- group: other
  href: https://artifacts.apis.io/golinks/hosts/golinks-hosts.yml
  title: ''
  type: Hosts
  url: hosts/golinks-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.golinks.io/terms.php
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.golinks.io/privacy.php
- group: commercial
  title: ''
  type: Pricing
  url: https://www.golinks.io/pricing.php
- group: docs
  title: ''
  type: Documentation
  url: https://docs.golinks.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoLinks
- group: auth
  href: https://artifacts.apis.io/golinks/scopes/golinks-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/golinks-scopes.yml
- group: auth
  href: https://artifacts.apis.io/golinks/security/golinks-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/golinks-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/golinks/security/golinks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/golinks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.golinks.io/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/golinks/gosearch-cursor-plugin
created: '2026-12-02'
description: GoLinks® revolutionizes information access and sharing through secure, intuitive short links called go/links. It provides a knowledge discovery and link management platform powered by generative AI, enabling enterprises to create, manage, and analyze short URLs for internal resources, documentation, and external marketing. The service offers analytics, access controls, and integrations with popular tools, helping teams improve knowledge sharing and reduce link sprawl across organizations.
image: https://www.golinks.io/d/images/preview/golinks-generic@2x.png
json_schemas:
- name: GetAdminAuditLogResponse
  property_count: 2
  slug: golinks-get-admin-audit-log-response
- name: GetMetricsGidResponse
  property_count: 3
  slug: golinks-get-metrics-gid-response
- name: PatchGolinksRequest
  property_count: 7
  slug: golinks-patch-golinks-request
- name: PostGolinksBulkRequest
  property_count: 4
  slug: golinks-post-golinks-bulk-request
- name: PostOauthRevokeRequest
  property_count: 1
  slug: golinks-post-oauth-revoke-request
- name: PostOauthTokenRequest
  property_count: 6
  slug: golinks-post-oauth-token-request
jsonld:
- class_count: 9
  name: Golinks Context
  property_count: 16
  slug: golinks-context
layout: provider
modified: '2026-12-02'
name: GoLinks
nav: Providers
network: true
overview: 'GoLinks is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, URL Shorteners, Knowledge Management, Enterprise, and Artificial Intelligence.


  The GoLinks catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GoLinks'' developer surface includes authentication, pricing, documentation, and 17 more developer resources.'
plans:
- name: GoLinks Plans Pricing
  plan_count: 4
  slug: golinks-plans-pricing
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: GoLinks API Rules
  rule_count: 52
  severity_counts:
    error: 47
    hint: 0
    info: 4
    warn: 1
  slug: golinks-rules
scopes:
- name: GoLinks Scopes
  scope_count: 5
  slug: golinks-scopes
  summary_line: 5 scopes · clientCredentials/authorizationCode
score:
  band: thin
  composite: 37.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.66
      facet: regulatory
      mean: 15.1
      score: 39.5
      weight: 0.15
    base: 33.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.52
  coverage:
    artifact_dirs: 20
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 30.0
    developer_ergonomics: 17.9
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 37.5
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/golinks/golinks-2026-12-08T212823.png
security:
- kind: authentication
  name: GoLinks Authentication
  slug: golinks-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: GoLinks Domain Security
  slug: golinks-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: GoLinks Vulnerability Disclosure
  slug: golinks-vulnerability-disclosure
  summary_line: no policy recorded
slug: golinks
tags:
- Company
- URL Shorteners
- Knowledge Management
- Enterprise
- Artificial Intelligence
website: https://www.golinks.io/
---
