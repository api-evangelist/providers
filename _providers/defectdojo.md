---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: DefectDojo provides a REST API for automation and integration, documented at the API reference page.
  name: DefectDojo API
  slug: defectdojo-api-2
- description: 'DefectDojo API as documented publicly: 20 operations. Contract generated from the documentation by API Evangelist (2026-11-15); not the provider''s own document.'
  name: DefectDojo API
  slug: defectdojo-api
artifact_total: 17
asyncapis:
- description: ''
  name: Defectdojo Webhooks
  slug: defectdojo-webhooks
common:
- group: other
  href: https://artifacts.apis.io/defectdojo/capabilities/defectdojo-capability-edges.yml
  title: DefectDojo Business Capability Map
  type: CapabilityMap
  url: capabilities/defectdojo-capability-edges.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://defectdojo.com/privacy-policy
- group: operate
  href: https://artifacts.apis.io/defectdojo/rate-limits/defectdojo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/defectdojo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/defectdojo/plans/defectdojo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/defectdojo-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/defectdojo/rules/defectdojo-rules.yml
  title: ''
  type: Spectral
  url: rules/defectdojo-rules.yml
- group: design
  href: https://artifacts.apis.io/defectdojo/json-ld/defectdojo-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/defectdojo-context.jsonld
- group: design
  href: https://artifacts.apis.io/defectdojo/vocabulary/defectdojo-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/defectdojo-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/defectdojo/asyncapi/defectdojo-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/defectdojo-webhooks.yml
- group: design
  href: https://artifacts.apis.io/defectdojo/data-model/defectdojo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/defectdojo-data-model.yml
- group: build
  href: https://artifacts.apis.io/defectdojo/cli/defectdojo-cli.yml
  title: ''
  type: CLI
  url: cli/defectdojo-cli.yml
- group: operate
  href: https://artifacts.apis.io/defectdojo/changelog/defectdojo-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/defectdojo-changelog.yml
- group: start
  href: https://artifacts.apis.io/defectdojo/sandbox/defectdojo-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/defectdojo-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.defectdojo.com/
- group: auth
  title: ''
  type: Security
  url: https://github.com/DefectDojo/django-DefectDojo/blob/master/readme-docs/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/defectdojo/authentication/defectdojo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/defectdojo-authentication.yml
- group: design
  href: https://artifacts.apis.io/defectdojo/conformance/defectdojo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/defectdojo-conformance.yml
- group: agent
  href: https://artifacts.apis.io/defectdojo/llms/defectdojo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/defectdojo-llms.txt
- group: auth
  href: https://artifacts.apis.io/defectdojo/well-known/defectdojo-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/defectdojo-support-security.txt
- group: auth
  href: https://artifacts.apis.io/defectdojo/well-known/defectdojo-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/defectdojo-security.txt
- group: auth
  href: https://artifacts.apis.io/defectdojo/well-known/defectdojo-documentation-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/defectdojo-documentation-security.txt
- group: auth
  href: https://artifacts.apis.io/defectdojo/well-known/defectdojo-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/defectdojo-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/defectdojo/well-known/defectdojo-community-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/defectdojo-community-security.txt
- group: auth
  href: https://artifacts.apis.io/defectdojo/well-known/defectdojo-beta-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/defectdojo-beta-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/defectdojo/well-known/defectdojo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/defectdojo-well-known.yml
- group: other
  href: https://artifacts.apis.io/defectdojo/hosts/defectdojo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/defectdojo-hosts.yml
- group: other
  href: https://artifacts.apis.io/defectdojo/vendors/defectdojo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/defectdojo-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.defectdojo.com
- group: company
  title: ''
  type: Newsroom
  url: https://defectdojo.com/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.defectdojo.com/releases/pro/changelog/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.defectdojo.com/asset_modelling/pro_hierarchy/finish_onboarding/
- group: auth
  href: https://artifacts.apis.io/defectdojo/security/defectdojo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/defectdojo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/defectdojo/security/defectdojo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/defectdojo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/defectdojo/security/defectdojo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/defectdojo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://defectdojo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.defectdojo.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.defectdojo.com/automation/api/api-v2-docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://defectdojo.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://defectdojo.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DefectDojo
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/defectdojo/agent-skills
coverage:
  checked: '2026-11-15'
  detail: Documentation provides API reference but no machine‑readable OpenAPI spec is publicly available.
  evidence:
  - status: 404
    url: https://docs.defectdojo.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: DefectDojo is an open source vulnerability management and application security posture management (ASPM) platform. It helps organizations aggregate, prioritize, and remediate security findings across tools and processes, offering both a free self‑hosted Community Edition and a cloud‑hosted Pro edition. Features include automated triage, AI‑assisted pull‑request fixes, integration with many scanners, and compliance reporting, enabling teams to streamline vulnerability remediation and improve their security posture.
image: https://defectdojo.com/hubfs/Brand%20and%20Logos/defectdojo-og-default.png
json_schemas:
- name: GetApiV2ExportManifestDescribesResponse
  property_count: 6
  slug: defectdojo-get-api-v2-export-manifest-describes-response
- name: GetApiV2ExportManifestResponse
  property_count: 10
  slug: defectdojo-get-api-v2-export-manifest-response
- name: GetApiV2ExportProductsIdResponse
  property_count: 11
  slug: defectdojo-get-api-v2-export-products-id-response
- name: PostApiV2FindingsGenerateReportRequest
  property_count: 5
  slug: defectdojo-post-api-v2-findings-generate-report-request
- name: PostApiV2ImportScanRequest
  property_count: 12
  slug: defectdojo-post-api-v2-import-scan-request
- name: PostApiV2ImportScanResponse
  property_count: 4
  slug: defectdojo-post-api-v2-import-scan-response
jsonld:
- class_count: 18
  name: Defectdojo Context
  property_count: 43
  slug: defectdojo-context
layout: provider
modified: '2026-11-15'
name: DefectDojo
nav: Providers
network: true
overview: 'DefectDojo is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Vulnerability Management, Application Security, DevSecOps, Compliance, and Penetration Testing.


  The DefectDojo catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  DefectDojo''s developer surface includes CLI, changelog, sandbox, authentication, getting-started guide, documentation, API reference, and 33 more developer resources.'
plans:
- name: DefectDojo Plans Pricing
  plan_count: 1
  slug: defectdojo-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 1
  name: DefectDojo Rate Limits
  slug: defectdojo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: DefectDojo API Rules
  rule_count: 43
  severity_counts:
    error: 38
    hint: 0
    info: 2
    warn: 3
  slug: defectdojo-rules
score:
  band: developing
  composite: 53.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.52
      facet: regulatory
      mean: 15.1
      score: 31.9
      weight: 0.15
    base: 51.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.91
  coverage:
    artifact_dirs: 27
    catalog_earned: 73.8
    catalog_earned_first_party: 16.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 35.6
    contract_quality: 32.9
    developer_ergonomics: 64.4
    discoverability: 76.8
    operational_transparency: 69.0
  previous_composite: 53.9
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: DefectDojo Authentication
  slug: defectdojo-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: DefectDojo Domain Security
  slug: defectdojo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: DefectDojo Vulnerability Disclosure
  slug: defectdojo-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: DefectDojo Trust Center
  slug: defectdojo-trust-center
  summary_line: SOC 2, GDPR
slug: defectdojo
tags:
- Vulnerability Management
- Application Security
- DevSecOps
- Compliance
- Penetration Testing
- SOC
- psirt
- Cloud Security
website: https://defectdojo.com/
---
