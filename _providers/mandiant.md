---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
  score: 28.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Mandiant Agentic Access
  operation_count: 22
  slug: mandiant-agentic-access
  summary_line: 22 operations · 11 acting
api_count: 2
apis:
- description: The Mandiant Advantage Threat Intelligence (MATI) API v3 provides programmatic access to Mandiant's threat intelligence, including indicators of compromise, finished intelligence reports, threat actor
  name: Mandiant Threat Intelligence API v3
  slug: mandiant-threat-intelligence-api-v3
- baseURL: https://threatintelligence.googleapis.com
  baseurl_source: declared
  description: Google Threat Intelligence API (threatintelligence.googleapis.com, v1beta), the Google Cloud successor surface for Mandiant threat intelligence; the contract is generated from Google's published Disco
  name: Mandiant Projects API
  slug: mandiant-projects-api
artifact_total: 52
common:
- group: other
  href: https://artifacts.apis.io/mandiant/overlays/mandiant-monitors-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mandiant-monitors-api-certification-overlay.yaml
- group: auth
  title: ''
  type: Security
  url: https://cloud.google.com/security/codemender
- group: auth
  href: https://artifacts.apis.io/mandiant/scopes/mandiant-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mandiant-scopes.yml
- group: other
  href: https://artifacts.apis.io/mandiant/capabilities/mandiant-capability-edges.yml
  title: Mandiant Business Capability Map
  type: CapabilityMap
  url: capabilities/mandiant-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mandiant/agentic-access/mandiant-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mandiant-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/mandiant/rate-limits/mandiant-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mandiant-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/mandiant/rules/mandiant-rules.yml
  title: ''
  type: Spectral
  url: rules/mandiant-rules.yml
- group: design
  href: https://artifacts.apis.io/mandiant/json-ld/mandiant-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mandiant-context.jsonld
- group: design
  href: https://artifacts.apis.io/mandiant/vocabulary/mandiant-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mandiant-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mandiant/data-model/mandiant-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mandiant-data-model.yml
- group: design
  href: https://artifacts.apis.io/mandiant/errors/mandiant-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mandiant-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mandiant/conformance/mandiant-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mandiant-conformance.yml
- group: other
  href: https://artifacts.apis.io/mandiant/hosts/mandiant-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mandiant-hosts.yml
- group: build
  href: https://artifacts.apis.io/mandiant/integrations/mandiant-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/mandiant-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/mandiant/vendors/mandiant-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mandiant-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.mandiant.com/home/asm-rn
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mandiant.com/home/eod-getting-started
- group: company
  title: ''
  type: Website
  url: https://mandiant.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.mandiant.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mandiant.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.mandiant.com/home/mati-threat-intelligence-api-v3
- group: company
  title: ''
  type: Blog
  url: https://cloud.google.com/blog/topics/threat-intelligence
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mandiant
- group: start
  title: ''
  type: Login
  url: https://advantage.mandiant.com
- group: auth
  href: https://artifacts.apis.io/mandiant/authentication/mandiant-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mandiant-authentication.yml
- group: design
  href: https://artifacts.apis.io/mandiant/lifecycle/mandiant-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mandiant-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mandiant/conventions/mandiant-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mandiant-conventions.yml
- group: agent
  href: https://artifacts.apis.io/mandiant/well-known/mandiant-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mandiant-well-known.yml
- group: auth
  href: https://artifacts.apis.io/mandiant/security/mandiant-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mandiant-domain-security.yml
created: '2026-07-17'
description: Mandiant, now part of Google Cloud, is a threat intelligence and cyber defense company whose Mandiant Advantage platform exposes several authenticated REST APIs documented at docs.mandiant.com. The Threat Intelligence (MATI) API v3 serves indicators, finished intelligence reports, threat actors, malware families, vulnerabilities and campaigns; the Digital Threat Monitoring API surfaces exposed credentials and brand/deep-and-dark-web threats; the Attack Surface Management API inventories an organization's external assets; and the Security Validation (MSV) API drives automated testing of security controls. These APIs authenticate with an API key and secret that is exchanged for a short-lived bearer access token. Mandiant's frontline threat data now also powers Google Threat Intelligence alongside VirusTotal.
image: https://avatars.githubusercontent.com/mandiant
json_schemas:
- name: action_user_profile_wrapped
  property_count: 1
  slug: mandiant-action-user-profile-wrapped
- name: action_wrapped
  property_count: 1
  slug: mandiant-action-wrapped
- name: action_wrapped_with_core_updates
  property_count: 2
  slug: mandiant-action-wrapped-with-core-updates
- name: Alert Analysis Operation
  property_count: 1
  slug: mandiant-alert-analysis-op
- name: Alert Audit Records
  property_count: 1
  slug: mandiant-alert-audit-records
- name: AlertDocument
  property_count: 14
  slug: mandiant-alert-document
- name: alert_format_wrapped
  property_count: 1
  slug: mandiant-alert-format-wrapped
- name: alert_profile_wrapped
  property_count: 1
  slug: mandiant-alert-profile-wrapped
- name: Alert
  property_count: 34
  slug: mandiant-alert
- name: api_user_wrapped
  property_count: 1
  slug: mandiant-api-user-wrapped
- name: builder_report_wrapped
  property_count: 1
  slug: mandiant-builder-report-wrapped
- name: cloud_profile_wrapped
  property_count: 1
  slug: mandiant-cloud-profile-wrapped
- name: config_submit
  property_count: 1
  slug: mandiant-config-submit
- name: Configuration
  property_count: 9
  slug: mandiant-configuration
- name: create_bulk_job
  property_count: 7
  slug: mandiant-create-bulk-job
- name: dns_server_wrapped
  property_count: 1
  slug: mandiant-dns-server-wrapped
- name: Raw Source Document
  property_count: 5
  slug: mandiant-doc
- name: Document Search Response
  property_count: 3
  slug: mandiant-doc-search-response
- name: email_profile_wrapped
  property_count: 1
  slug: mandiant-email-profile-wrapped
- name: email_rule_wrapped
  property_count: 1
  slug: mandiant-email-rule-wrapped
- name: Email Setting
  property_count: 7
  slug: mandiant-email-setting
- name: event_filter_rule_create_payload
  property_count: 4
  slug: mandiant-event-filter-rule-create-payload
- name: File Attachments
  property_count: 1
  slug: mandiant-file-attachments
- name: file_library_object
  property_count: 13
  slug: mandiant-file-library-object
- name: Finding
  property_count: 12
  slug: mandiant-finding
- name: integration_type
  property_count: 0
  slug: mandiant-integration-type
- name: ListConfigurationRevisionsResponse
  property_count: 2
  slug: mandiant-list-configuration-revisions-response
- name: monitor_group_wrapped
  property_count: 1
  slug: mandiant-monitor-group-wrapped
- name: Monitor
  property_count: 16
  slug: mandiant-monitor
- name: msi_integration
  property_count: 1
  slug: mandiant-msi-integration
- name: node_wrapped
  property_count: 1
  slug: mandiant-node-wrapped
- name: ntp_server_wrapped
  property_count: 1
  slug: mandiant-ntp-server-wrapped
- name: Operation
  property_count: 5
  slug: mandiant-operation
- name: pending_node_wrapped
  property_count: 1
  slug: mandiant-pending-node-wrapped
- name: proxy_comm_wrapped
  property_count: 1
  slug: mandiant-proxy-comm-wrapped
- name: run_action-action
  property_count: 0
  slug: mandiant-run-action-action
- name: run_job
  property_count: 15
  slug: mandiant-run-job
- name: search
  property_count: 5
  slug: mandiant-search
- name: security_zone_attribute
  property_count: 3
  slug: mandiant-security-zone-attribute
- name: security_zone
  property_count: 4
  slug: mandiant-security-zone
- name: sleep_action
  property_count: 1
  slug: mandiant-sleep-action
- name: user_wrapped
  property_count: 1
  slug: mandiant-user-wrapped
- name: Verifeid Domain
  property_count: 14
  slug: mandiant-verified-domain
jsonld:
- class_count: 120
  name: Mandiant Context
  property_count: 385
  slug: mandiant-context
layout: provider
modified: '2026-09-16'
name: Mandiant
nav: Providers
network: true
overview: 'Mandiant is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Projects API, and 1 more. Tagged areas include Company, Security, Threat Intelligence, Cybersecurity, and Incident Response.


  The Mandiant catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Mandiant''s developer surface includes changelog, getting-started guide, documentation, API reference, engineering blog, authentication, and 23 more developer resources.'
random_paper: 4
rate_limits:
- limit_count: 6
  name: Mandiant Rate Limits
  slug: mandiant-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Mandiant API Rules
  rule_count: 63
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 3
  slug: mandiant-rules
scopes:
- name: Mandiant Scopes
  scope_count: 1
  slug: mandiant-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: developing
  composite: 54.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 15.1
      score: 28.3
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 50.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.99
  coverage:
    artifact_dirs: 32
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 83.0
    developer_ergonomics: 51.2
    discoverability: 73.2
    operational_transparency: 57.1
  previous_composite: 54.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/mandiant/mandiant-2026-07-25T230027.png
security:
- kind: authentication
  name: Mandiant Authentication
  slug: mandiant-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Mandiant Domain Security
  slug: mandiant-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: mandiant
tags:
- Company
- Security
- Threat Intelligence
- Cybersecurity
- Incident Response
- Attack Surface Management
- Vulnerability Intelligence
- Malware
- Google Cloud
website: https://mandiant.com
---
