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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: OctoPrint REST API documentation
  name: OctoPrint REST API
  slug: octoprint-rest-api
- description: 'OctoPrint API as documented publicly: 54 operations. Contract generated from the documentation by API Evangelist (2026-10-28); not the provider''s own document.'
  name: OctoPrint API
  slug: octoprint-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/octoprint/capabilities/octoprint-capability-edges.yml
  title: OctoPrint Business Capability Map
  type: CapabilityMap
  url: capabilities/octoprint-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/octoprint/rules/octoprint-rules.yml
  title: ''
  type: Spectral
  url: rules/octoprint-rules.yml
- group: design
  href: https://artifacts.apis.io/octoprint/json-ld/octoprint-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/octoprint-context.jsonld
- group: design
  href: https://artifacts.apis.io/octoprint/vocabulary/octoprint-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/octoprint-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/octoprint/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/octoprint/data-model/octoprint-data-model.yml
  title: ''
  type: DataModel
  url: data-model/octoprint-data-model.yml
- group: auth
  href: https://artifacts.apis.io/octoprint/authentication/octoprint-authentication.yml
  title: ''
  type: Authentication
  url: authentication/octoprint-authentication.yml
- group: design
  href: https://artifacts.apis.io/octoprint/conformance/octoprint-conformance.yml
  title: ''
  type: Conformance
  url: conformance/octoprint-conformance.yml
- group: auth
  href: https://artifacts.apis.io/octoprint/well-known/octoprint-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/octoprint-security.txt
- group: agent
  href: https://artifacts.apis.io/octoprint/well-known/octoprint-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/octoprint-well-known.yml
- group: other
  href: https://artifacts.apis.io/octoprint/hosts/octoprint-hosts.yml
  title: ''
  type: Hosts
  url: hosts/octoprint-hosts.yml
- group: other
  href: https://artifacts.apis.io/octoprint/vendors/octoprint-vendors.yml
  title: ''
  type: Vendors
  url: vendors/octoprint-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://octoprint.org/help/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.octoprint.org/
- group: auth
  title: ''
  type: Security
  url: https://octoprint.org/security/
- group: company
  title: ''
  type: Newsroom
  url: https://octoprint.org/media/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.octoprint.org/
- group: auth
  href: https://artifacts.apis.io/octoprint/security/octoprint-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/octoprint-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/octoprint/security/octoprint-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/octoprint-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://octoprint.org/
- group: company
  title: ''
  type: Blog
  url: https://octoprint.org/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://octoprint.org/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OctoPrint
- group: other
  href: https://artifacts.apis.io/octoprint/privacy/octoprint-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/octoprint-privacy-policy.yml
coverage:
  checked: '2026-10-28'
  detail: OctoPrint provides public REST API documentation but no machine‑readable OpenAPI or other spec.
  evidence:
  - status: 200
    url: https://docs.octoprint.org/en/main/api/index.html
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: 'OctoPrint is a company surfaced via the API Evangelist harvest backlog (source: new-submission) and added to the network as a stub for full-pipeline profiling.'
image: https://octoprint.org/assets/img/octoprint-600x400.png
json_schemas:
- name: PostApiConnectionRequest
  property_count: 6
  slug: octoprint-post-api-connection-request
- name: PostApiFilesLocalSomeFolderSomeModelStlRequest
  property_count: 8
  slug: octoprint-post-api-files-local-some-folder-some-model-stl-request
- name: PostApiFilesLocalWhistleV2GcodeRequest
  property_count: 8
  slug: octoprint-post-api-files-local-whistle-v2-gcode-request
- name: PostApiPrinterToolRequest
  property_count: 6
  slug: octoprint-post-api-printer-tool-request
- name: PostApiUtilTestRequest
  property_count: 22
  slug: octoprint-post-api-util-test-request
- name: PostApiUtilTestResponse
  property_count: 16
  slug: octoprint-post-api-util-test-response
jsonld:
- class_count: 67
  name: Octoprint Context
  property_count: 132
  slug: octoprint-context
layout: provider
modified: '2026-10-28'
name: OctoPrint
nav: Providers
network: true
overview: 'OctoPrint is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, 3D Printing, Open Source, IoT, and Maker.


  The OctoPrint catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OctoPrint''s developer surface includes authentication, support, documentation, engineering blog, and 20 more developer resources.'
random_paper: 34
rate_limits:
- limit_count: 0
  name: OctoPrint Rate Limits
  slug: octoprint-rate-limits
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: OctoPrint API Rules
  rule_count: 12
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 2
  slug: octoprint-rules
score:
  band: thin
  composite: 29.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.65
      facet: regulatory
      mean: 15.1
      score: 26.1
      weight: 0.15
    base: 27.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.45
  coverage:
    artifact_dirs: 30
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 24.9
    discoverability: 60.7
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.5
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/octoprint/octoprint-2026-11-03T140433.png
security:
- kind: authentication
  name: OctoPrint Authentication
  slug: octoprint-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: OctoPrint Domain Security
  slug: octoprint-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: OctoPrint Vulnerability Disclosure
  slug: octoprint-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: octoprint
tags:
- Company
- 3D Printing
- Open Source
- IoT
- Maker
website: https://octoprint.org/
---
