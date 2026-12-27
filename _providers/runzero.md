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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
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
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 81
  human_in_the_loop: 4
  name: runZero Agentic Access
  operation_count: 184
  slug: runzero-agentic-access
  summary_line: 184 operations · 81 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: https://console.runzero.com/api/v1.0
  baseurl_source: declared
  description: Requires Account key (starts with CT), or OAuth
  name: runZero Account API
  slug: runzero-account-api
- baseURL: https://console.runzero.com/api/v1.0
  baseurl_source: declared
  description: Cisco Smart Net Total Care integration endpoints. Requires Organization key (starts with OT), Account key (starts with CT), or OAuth.
  name: runZero Cisco SNTC API
  slug: runzero-cisco-sntc-api
- baseURL: https://console.runzero.com/api/v1.0
  baseurl_source: declared
  description: Requires Export token (starts with ET), Organization key (starts with OT), Account key (starts with CT), or OAuth
  name: runZero Export API
  slug: runzero-export-api
- baseURL: https://console.runzero.com/api/v1.0
  baseurl_source: declared
  description: Requires Organization key (starts with OT), Account key (starts with CT), or OAuth
  name: runZero Import API
  slug: runzero-import-api
- baseURL: https://console.runzero.com/api/v1.0
  baseurl_source: declared
  description: Requires Organization key (starts with OT), Account key (starts with CT), or OAuth
  name: runZero Organization API
  slug: runzero-organization-api
- baseURL: https://console.runzero.com/api/v1.0
  baseurl_source: declared
  description: Unauthenticated
  name: runZero Public API
  slug: runzero-public-api
- baseURL: https://console.runzero.com/api/v1.0
  baseurl_source: declared
  description: ServiceNow integration endpoints. Requires Organization key (starts with OT), Account key (starts with CT), or OAuth.
  name: runZero Service Now API
  slug: runzero-servicenow-api
- baseURL: https://console.runzero.com/api/v1.0
  baseurl_source: declared
  description: Splunk-friendly export endpoints. Requires Export token (starts with ET), Organization key (starts with OT), Account key (starts with CT), or OAuth.
  name: runZero Splunk API
  slug: runzero-splunk-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/runzero/agentic-access/runzero-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/runzero-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/runzero/rules/runzero-rules.yml
  title: ''
  type: Spectral
  url: rules/runzero-rules.yml
- group: design
  href: https://artifacts.apis.io/runzero/json-ld/runzero-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/runzero-context.jsonld
- group: design
  href: https://artifacts.apis.io/runzero/vocabulary/runzero-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/runzero-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/runzero/data-model/runzero-data-model.yml
  title: ''
  type: DataModel
  url: data-model/runzero-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.runzero.com/
- group: auth
  title: ''
  type: Security
  url: https://www.runzero.com/security/
- group: design
  href: https://artifacts.apis.io/runzero/errors/runzero-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/runzero-problem-types.yml
- group: design
  href: https://artifacts.apis.io/runzero/conformance/runzero-conformance.yml
  title: ''
  type: Conformance
  url: conformance/runzero-conformance.yml
- group: agent
  href: https://artifacts.apis.io/runzero/llms/runzero-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/runzero-llms.txt
- group: auth
  href: https://artifacts.apis.io/runzero/well-known/runzero-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/runzero-security.txt
- group: auth
  href: https://artifacts.apis.io/runzero/well-known/runzero-play-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/runzero-play-security.txt
- group: auth
  href: https://artifacts.apis.io/runzero/well-known/runzero-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/runzero-help-security.txt
- group: auth
  href: https://artifacts.apis.io/runzero/well-known/runzero-console-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/runzero-console-security.txt
- group: agent
  href: https://artifacts.apis.io/runzero/well-known/runzero-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/runzero-well-known.yml
- group: other
  href: https://artifacts.apis.io/runzero/hosts/runzero-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/runzero-hosts.yml
- group: other
  href: https://artifacts.apis.io/runzero/vendors/runzero-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/runzero-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.runzero.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.runzero.com/legal/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.runzero.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.runzero.com/about/newsroom/
- group: start
  title: ''
  type: Login
  url: https://console.runzero.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/runZeroInc
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.runzero.com/blog/releases/
- group: company
  title: ''
  type: Blog
  url: https://www.runzero.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://console.runzero.com/team/sso/idp
- group: docs
  title: ''
  type: Documentation
  url: https://help.runzero.com/
- group: auth
  href: https://artifacts.apis.io/runzero/authentication/runzero-authentication.yml
  title: ''
  type: Authentication
  url: authentication/runzero-authentication.yml
- group: auth
  href: https://artifacts.apis.io/runzero/security/runzero-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/runzero-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/runzero/security/runzero-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/runzero-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/runzero/security/runzero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/runzero-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.runzero.com
created: '2026-12-20'
description: runZero provides an Exposure Management platform that discovers, maps, and secures IT, OT, IoT, cloud, mobile, and remote assets without agents or credentials. The solution offers total attack surface visibility, full‑spectrum exposure detection, risk prioritization, compliance reporting, and AI‑assisted workflows, helping organizations proactively reduce blind spots and improve security posture.
image: https://www.runzero.com/uploads/assets/5-0/5.0-OG_Platform.webp
json_schemas:
- name: Asset
  property_count: 52
  slug: runzero-asset
- name: BaseCustomIntegration
  property_count: 3
  slug: runzero-base-custom-integration
- name: Certificate
  property_count: 37
  slug: runzero-certificate
- name: ScanOptions
  property_count: 33
  slug: runzero-scan-options
- name: ScanTemplate
  property_count: 36
  slug: runzero-scan-template
- name: Service
  property_count: 57
  slug: runzero-service
jsonld:
- class_count: 112
  name: Runzero Context
  property_count: 495
  slug: runzero-context
layout: provider
modified: '2026-12-20'
name: runZero
nav: Providers
network: true
overview: 'runZero publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Cisco SNTC API, Export API, and 5 more. Tagged areas include Exposure Management, Asset Fingerprinting, IT Security, OT Security, and IoT Security.


  The runZero catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  runZero''s developer surface includes support, pricing, changelog, engineering blog, getting-started guide, documentation, authentication, and 25 more developer resources.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: runZero API Rules
  rule_count: 68
  severity_counts:
    error: 52
    hint: 0
    info: 5
    warn: 11
  slug: runzero-rules
scopes:
- name: runZero Scopes
  scope_count: 0
  slug: runzero-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 51.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.73
      facet: regulatory
      mean: 15.1
      score: 40.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.41
  coverage:
    artifact_dirs: 20
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 69.9
    developer_ergonomics: 39.5
    discoverability: 85.7
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: runZero Authentication
  slug: runzero-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: runZero Domain Security
  slug: runzero-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: runZero Vulnerability Disclosure
  slug: runzero-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: runZero Trust Center
  slug: runzero-trust-center
  summary_line: SOC 2
slug: runzero
tags:
- Exposure Management
- Asset Fingerprinting
- IT Security
- OT Security
- IoT Security
- Compliance
- Vulnerability Management
website: https://www.runzero.com
---
