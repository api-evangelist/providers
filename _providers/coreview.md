---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.1
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://apiproxy.coreview.com
  baseurl_source: declared
  description: The Connect API from CoreView — 1 operation(s) for connect.
  name: CoreView Connect API
  slug: coreview-connect-api
- baseURL: https://apiproxy.coreview.com
  baseurl_source: declared
  description: The Public API from CoreView — 1 operation(s) for public.
  name: CoreView Public API
  slug: coreview-public-api
- baseURL: https://apiproxy.coreview.com
  baseurl_source: declared
  description: The Teams API from CoreView — 1 operation(s) for teams.
  name: CoreView Teams API
  slug: coreview-teams-api
artifact_total: 11
common:
- group: operate
  href: https://artifacts.apis.io/coreview/rate-limits/coreview-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coreview-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/coreview/rules/coreview-rules.yml
  title: ''
  type: Spectral
  url: rules/coreview-rules.yml
- group: design
  href: https://artifacts.apis.io/coreview/json-ld/coreview-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/coreview-context.jsonld
- group: design
  href: https://artifacts.apis.io/coreview/vocabulary/coreview-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/coreview-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/coreview/data-model/coreview-data-model.yml
  title: ''
  type: DataModel
  url: data-model/coreview-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.coreview.com/security
- group: design
  href: https://artifacts.apis.io/coreview/conformance/coreview-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coreview-conformance.yml
- group: other
  href: https://artifacts.apis.io/coreview/hosts/coreview-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coreview-hosts.yml
- group: other
  href: https://artifacts.apis.io/coreview/vendors/coreview-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coreview-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.coreview.com/terms-conditions
- group: operate
  title: ''
  type: StatusPage
  url: https://status.coreview.com/
- group: auth
  title: ''
  type: Security
  url: https://www.coreview.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.coreview.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.coreview.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.coreview.com/newsroom
- group: operate
  title: ''
  type: ChangeLog
  url: https://help.coreview.com/en_US/release-notes
- group: company
  title: ''
  type: Blog
  url: https://www.coreview.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://help.coreview.com/en_US/onboarding-process/onboarding-registration
- group: docs
  title: ''
  type: Documentation
  url: https://help.coreview.com/
- group: auth
  href: https://artifacts.apis.io/coreview/security/coreview-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/coreview-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/coreview/security/coreview-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coreview-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.coreview.com/
- group: commercial
  href: https://artifacts.apis.io/coreview/terms/coreview-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coreview-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coreview/privacy/coreview-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coreview-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coreview/compliance/coreview-compliance.yml
  title: ''
  type: Attestations
  url: compliance/coreview-compliance.yml
- group: other
  href: https://artifacts.apis.io/coreview/eligibility/coreview-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coreview-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/coreview/data-license/coreview-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/coreview-data-license.yml
coverage:
  checked: '2026-10-11'
  detail: Helpjuice knowledge base provides API documentation but no machine‑readable spec such as OpenAPI, GraphQL or AsyncAPI.
  evidence:
  - status: 200
    url: https://help.coreview.com/en_US/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-11'
description: CoreView provides Microsoft 365 cyber resilience solutions for enterprises, offering tools for policy enforcement, configuration resilience, privilege management, and tenant segmentation. Their platform helps organizations secure, manage, and automate Microsoft 365 environments, delivering risk insights, backup, and compliance across thousands of settings.
json_schemas:
- name: PostConnectTokenRequest
  property_count: 2
  slug: coreview-post-connect-token-request
- name: PostConnectTokenResponse
  property_count: 4
  slug: coreview-post-connect-token-response
- name: PostTeamsTeamidChannelsChannelidMessagesRequest
  property_count: 2
  slug: coreview-post-teams-teamid-channels-channelid-messages-request
jsonld:
- class_count: 3
  name: Coreview Context
  property_count: 7
  slug: coreview-context
layout: provider
modified: '2026-10-11'
name: CoreView
nav: Providers
network: true
overview: 'CoreView is listed with 3 APIs on the [APIs.io](https://apis.io/) network: Connect API, Public API, and Teams API. Tagged areas include Microsoft 365, Tenant Resilience, Configuration Management, Identity Security, and License Optimization.


  The CoreView catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CoreView''s developer surface includes pricing, changelog, engineering blog, getting-started guide, documentation, and 22 more developer resources.'
random_paper: 28
rate_limits:
- limit_count: 1
  name: CoreView Rate Limits
  slug: coreview-rate-limits
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: CoreView API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: coreview-rules
score:
  band: developing
  composite: 40.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.03
  coverage:
    artifact_dirs: 26
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 23.3
    discoverability: 69.6
    operational_transparency: 61.9
  previous_composite: 40.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/coreview/coreview-2026-11-03T125333.png
security:
- kind: domain-security
  name: CoreView Domain Security
  slug: coreview-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: CoreView Trust Center
  slug: coreview-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27018, GDPR
slug: coreview
tags:
- Microsoft 365
- Tenant Resilience
- Configuration Management
- Identity Security
- License Optimization
- SharePoint Control
- Enterprise Saas
website: https://www.coreview.com/
---
