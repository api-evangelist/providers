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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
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
  score: 38.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Register builds, ingest telemetry, and inspect application issues.
  name: Interfere API
  slug: interfere-api
- baseURL: https://api.interfere.com
  baseurl_source: declared
  description: Register builds, ingest telemetry, and inspect application issues. Build operations authenticate with a secret app key; SDK ingestion uses a publishable app key. Dashboard operations require a Clerk s
  name: Interfere API API
  slug: interfere-api-api
artifact_total: 15
common:
- group: design
  href: https://artifacts.apis.io/interfere/rules/interfere-rules.yml
  title: ''
  type: Spectral
  url: rules/interfere-rules.yml
- group: design
  href: https://artifacts.apis.io/interfere/json-ld/interfere-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/interfere-context.jsonld
- group: design
  href: https://artifacts.apis.io/interfere/vocabulary/interfere-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/interfere-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/interfere/plans/interfere-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/interfere-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/interfere/data-model/interfere-data-model.yml
  title: ''
  type: DataModel
  url: data-model/interfere-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://interfere.com/security
- group: auth
  href: https://artifacts.apis.io/interfere/authentication/interfere-authentication.yml
  title: ''
  type: Authentication
  url: authentication/interfere-authentication.yml
- group: design
  href: https://artifacts.apis.io/interfere/errors/interfere-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/interfere-problem-types.yml
- group: design
  href: https://artifacts.apis.io/interfere/conformance/interfere-conformance.yml
  title: ''
  type: Conformance
  url: conformance/interfere-conformance.yml
- group: agent
  href: https://artifacts.apis.io/interfere/llms/interfere-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/interfere-llms.txt
- group: auth
  href: https://artifacts.apis.io/interfere/well-known/interfere-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/interfere-security.txt
- group: agent
  href: https://artifacts.apis.io/interfere/well-known/interfere-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/interfere-well-known.yml
- group: other
  href: https://artifacts.apis.io/interfere/hosts/interfere-hosts.yml
  title: ''
  type: Hosts
  url: hosts/interfere-hosts.yml
- group: other
  href: https://artifacts.apis.io/interfere/vendors/interfere-vendors.yml
  title: ''
  type: Vendors
  url: vendors/interfere-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://interfere.com/legal/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://status.interfere.com/
- group: start
  title: ''
  type: SignUp
  url: https://interfere.com/auth/sign-up
- group: auth
  title: ''
  type: Security
  url: https://interfere.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://interfere.com/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://interfere.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/interfere-inc
- group: docs
  title: ''
  type: Documentation
  url: https://interfere.com/docs
- group: company
  title: ''
  type: Blog
  url: https://interfere.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://interfere.com/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://interfere.com/changelog
- group: auth
  href: https://artifacts.apis.io/interfere/security/interfere-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/interfere-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/interfere/security/interfere-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/interfere-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/interfere/security/interfere-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/interfere-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://interfere.com
created: '2026-12-17'
description: Interfere empowers engineers, product managers and designers with real-time visibility into production issues, bugs, and performance anomalies. By aggregating telemetry and error data across services, it provides actionable insights that help teams ship faster and maintain reliability. The platform offers dashboards, alerts, and integrations to streamline incident response and improve overall software quality.
image: https://interfere.com/og/opengraph-image.png
json_schemas:
- name: CreateReleaseResponse
  property_count: 7
  slug: interfere-create-release-response
- name: IdentifySessionRequest
  property_count: 13
  slug: interfere-identify-session-request
- name: MergeTenantsResponse
  property_count: 4
  slug: interfere-merge-tenants-response
- name: ReleasesConfigResponse
  property_count: 3
  slug: interfere-releases-config-response
- name: SourceMapPublicationStatus
  property_count: 9
  slug: interfere-source-map-publication-status
- name: SourceMapUploadSessionResponse
  property_count: 4
  slug: interfere-source-map-upload-session-response
jsonld:
- class_count: 64
  name: Interfere Context
  property_count: 113
  slug: interfere-context
layout: provider
modified: '2026-12-17'
name: Interfere
nav: Providers
network: true
overview: 'Interfere publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Company, Observability, DevOps, Monitoring, and Incident Response.


  The Interfere catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Interfere''s developer surface includes authentication, signup flow, pricing, documentation, engineering blog, getting-started guide, API reference, and 22 more developer resources.'
plans:
- name: Interfere Plans Pricing
  plan_count: 4
  slug: interfere-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Interfere API Rules
  rule_count: 65
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 2
  slug: interfere-rules
score:
  band: strong
  composite: 57.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.36
      facet: regulatory
      mean: 15.1
      score: 37.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.39
  coverage:
    artifact_dirs: 19
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 60.3
    developer_ergonomics: 41.9
    discoverability: 83.9
    operational_transparency: 28.6
  previous_composite: 57.4
  provenance:
    conformance: first-party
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
    score: 37.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Interfere Authentication
  slug: interfere-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Interfere Domain Security
  slug: interfere-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Interfere Vulnerability Disclosure
  slug: interfere-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Interfere Trust Center
  slug: interfere-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: interfere
tags:
- Company
- Observability
- DevOps
- Monitoring
- Incident Response
website: https://interfere.com
---
