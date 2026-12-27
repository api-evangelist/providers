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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 30.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 45
  human_in_the_loop: 1
  name: Kenna Security Agentic Access
  operation_count: 120
  slug: kenna-security-agentic-access
  summary_line: 120 operations · 45 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: 'REST API for the Kenna / Cisco Vulnerability Management platform: manage assets, asset groups, applications, findings, fixes, vulnerabilities, vulnerability intelligence, connectors, data exports, das'
  name: Cisco Vulnerability Management API (Kenna)
  slug: cisco-vulnerability-management-api-kenna
- baseURL: https://api.kennasecurity.com
  baseurl_source: declared
  description: The APPLICATION REPORTING API from Kenna Security — 3 operation(s) for application reporting.
  name: Kenna Security APPLICATION REPORTING API
  slug: kenna-security-application-reporting-api
- baseURL: https://api.kennasecurity.com
  baseurl_source: declared
  description: The APPLICATIONS API from Kenna Security — 2 operation(s) for applications.
  name: Kenna Security APPLICATIONS API
  slug: kenna-security-applications-api
- baseURL: https://api.kennasecurity.com
  baseurl_source: declared
  description: The ASSET GROUP REPORTING API from Kenna Security — 12 operation(s) for asset group reporting.
  name: Kenna Security ASSET GROUP REPORTING API
  slug: kenna-security-asset-group-reporting-api
- baseURL: https://api.kennasecurity.com
  baseurl_source: declared
  description: The ASSET GROUPS API from Kenna Security — 6 operation(s) for asset groups.
  name: Kenna Security ASSET GROUPS API
  slug: kenna-security-asset-groups-api
- baseURL: https://api.kennasecurity.com
  baseurl_source: declared
  description: The ASSET TAGGING API from Kenna Security — 1 operation(s) for asset tagging.
  name: Kenna Security ASSET TAGGING API
  slug: kenna-security-asset-tagging-api
- baseURL: https://api.kennasecurity.com
  baseurl_source: declared
  description: The ASSETS API from Kenna Security — 7 operation(s) for assets.
  name: Kenna Security ASSETS API
  slug: kenna-security-assets-api
- baseURL: https://api.kennasecurity.com
  baseurl_source: declared
  description: The AUDIT LOGS API from Kenna Security — 1 operation(s) for audit logs.
  name: Kenna Security AUDIT LOGS API
  slug: kenna-security-audit-logs-api
- baseURL: https://api.kennasecurity.com
  baseurl_source: declared
  description: The CONNECTOR RUNS API from Kenna Security — 4 operation(s) for connector runs.
  name: Kenna Security CONNECTOR RUNS API
  slug: kenna-security-connector-runs-api
- baseURL: https://api.kennasecurity.com
  baseurl_source: declared
  description: The CONNECTORS API from Kenna Security — 2 operation(s) for connectors.
  name: Kenna Security CONNECTORS API
  slug: kenna-security-connectors-api
- baseURL: https://api.kennasecurity.com
  baseurl_source: declared
  description: The CVES API from Kenna Security — 1 operation(s) for cves.
  name: Kenna Security CVES API
  slug: kenna-security-cves-api
- baseURL: https://api.kennasecurity.com
  baseurl_source: declared
  description: The DASHBOARD GROUPS API from Kenna Security — 2 operation(s) for dashboard groups.
  name: Kenna Security DASHBOARD GROUPS API
  slug: kenna-security-dashboard-groups-api
- baseURL: https://api.kennasecurity.com
  baseurl_source: declared
  description: The DATA EXPORT API from Kenna Security — 3 operation(s) for data export.
  name: Kenna Security DATA EXPORT API
  slug: kenna-security-data-export-api
- baseURL: https://api.kennasecurity.com
  baseurl_source: declared
  description: The ENTITLEMENTS API from Kenna Security — 1 operation(s) for entitlements.
  name: Kenna Security ENTITLEMENTS API
  slug: kenna-security-entitlements-api
- baseURL: https://api.kennasecurity.com
  baseurl_source: declared
  description: The FINDINGS API from Kenna Security — 3 operation(s) for findings.
  name: Kenna Security FINDINGS API
  slug: kenna-security-findings-api
- baseURL: https://api.kennasecurity.com
  baseurl_source: declared
  description: The FIXES API from Kenna Security — 4 operation(s) for fixes.
  name: Kenna Security FIXES API
  slug: kenna-security-fixes-api
- baseURL: https://api.kennasecurity.com
  baseurl_source: declared
  description: The HIGH RISK VULNERABILITY DENSITIES API from Kenna Security — 1 operation(s) for high risk vulnerability densities.
  name: Kenna Security HIGH RISK VULNERABILITY DENSITIES API
  slug: kenna-security-high-risk-vulnerability-densities-api
- baseURL: https://api.kennasecurity.com
  baseurl_source: declared
  description: The INFERENCE V1 (Legacy) API from Kenna Security — 2 operation(s) for inference v1 (legacy).
  name: Kenna Security INFERENCE V1 (Legacy) API
  slug: kenna-security-inference-v1-legacy-api
- baseURL: https://api.kennasecurity.com
  baseurl_source: declared
  description: The INFERENCE V2 (Legacy) API from Kenna Security — 1 operation(s) for inference v2 (legacy).
  name: Kenna Security INFERENCE V2 (Legacy) API
  slug: kenna-security-inference-v2-legacy-api
- baseURL: https://api.kennasecurity.com
  baseurl_source: declared
  description: The INFERENCE V3 - Cves API from Kenna Security — 1 operation(s) for inference v3 - cves.
  name: Kenna Security INFERENCE V3 - Cves API
  slug: kenna-security-inference-v3-cves-api
- baseURL: https://api.kennasecurity.com
  baseurl_source: declared
  description: The INFERENCE V3 - Osquery API from Kenna Security — 1 operation(s) for inference v3 - osquery.
  name: Kenna Security INFERENCE V3 - Osquery API
  slug: kenna-security-inference-v3-osquery-api
- baseURL: https://api.kennasecurity.com
  baseurl_source: declared
  description: The INTEGRATIONS API from Kenna Security — 2 operation(s) for integrations.
  name: Kenna Security INTEGRATIONS API
  slug: kenna-security-integrations-api
- baseURL: https://api.kennasecurity.com
  baseurl_source: declared
  description: The REMEDIATION SCORE API from Kenna Security — 1 operation(s) for remediation score.
  name: Kenna Security REMEDIATION SCORE API
  slug: kenna-security-remediation-score-api
- baseURL: https://api.kennasecurity.com
  baseurl_source: declared
  description: The ROLES API from Kenna Security — 7 operation(s) for roles.
  name: Kenna Security ROLES API
  slug: kenna-security-roles-api
- baseURL: https://api.kennasecurity.com
  baseurl_source: declared
  description: The SLA ADHERENCE API from Kenna Security — 1 operation(s) for sla adherence.
  name: Kenna Security SLA ADHERENCE API
  slug: kenna-security-sla-adherence-api
- baseURL: https://api.kennasecurity.com
  baseurl_source: declared
  description: The STACKS API from Kenna Security — 4 operation(s) for stacks.
  name: Kenna Security STACKS API
  slug: kenna-security-stacks-api
- baseURL: https://api.kennasecurity.com
  baseurl_source: declared
  description: The USERS API from Kenna Security — 3 operation(s) for users.
  name: Kenna Security USERS API
  slug: kenna-security-users-api
- baseURL: https://api.kennasecurity.com
  baseurl_source: declared
  description: The VULNERABILITIES API from Kenna Security — 8 operation(s) for vulnerabilities.
  name: Kenna Security VULNERABILITIES API
  slug: kenna-security-vulnerabilities-api
- baseURL: https://api.kennasecurity.com
  baseurl_source: declared
  description: The VULNERABILITY INTELLIGENCE+ API from Kenna Security — 9 operation(s) for vulnerability intelligence+.
  name: Kenna Security VULNERABILITY INTELLIGENCE+ API
  slug: kenna-security-vulnerability-intelligence-api
artifact_total: 113
common:
- group: other
  href: https://artifacts.apis.io/kenna-security/capabilities/kenna-security-capability-edges.yml
  title: Kenna Security Business Capability Map
  type: CapabilityMap
  url: capabilities/kenna-security-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/kenna-security/rate-limits/kenna-security-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kenna-security-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/kenna-security/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/kenna-security/integrations/kenna-security-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/kenna-security-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/kenna-security/agentic-access/kenna-security-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kenna-security-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/kenna-security/rules/kenna-security-rules.yml
  title: ''
  type: Spectral
  url: rules/kenna-security-rules.yml
- group: design
  href: https://artifacts.apis.io/kenna-security/json-ld/kenna-security-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kenna-security-context.jsonld
- group: design
  href: https://artifacts.apis.io/kenna-security/vocabulary/kenna-security-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kenna-security-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kenna-security/data-model/kenna-security-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kenna-security-data-model.yml
- group: design
  href: https://artifacts.apis.io/kenna-security/errors/kenna-security-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kenna-security-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kenna-security/conformance/kenna-security-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kenna-security-conformance.yml
- group: other
  href: https://artifacts.apis.io/kenna-security/hosts/kenna-security-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kenna-security-hosts.yml
- group: other
  href: https://artifacts.apis.io/kenna-security/vendors/kenna-security-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kenna-security-vendors.yml
- group: build
  href: https://artifacts.apis.io/kenna-security/packages/kenna-security-packages.yml
  title: ''
  type: SDKs
  url: packages/kenna-security-packages.yml
- group: other
  title: Cisco
  type: ParentCompany
  url: https://apis.io/providers/cisco/
- group: company
  title: ''
  type: Website
  url: https://www.kennasecurity.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apidocs.kennasecurity.com
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.kennasecurity.com/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.kennasecurity.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://apidocs.kennasecurity.com/docs/getting-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://apidocs.kennasecurity.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://learn-cloudsecurity.cisco.com/vulnerability-management-resources
- group: operate
  title: ''
  type: Support
  url: https://help.kennasecurity.com/hc/en-us
- group: operate
  title: ''
  type: StatusPage
  url: https://status.kennasecurity.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/KennaSecurity
- group: auth
  href: https://artifacts.apis.io/kenna-security/authentication/kenna-security-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kenna-security-authentication.yml
- group: design
  href: https://artifacts.apis.io/kenna-security/conventions/kenna-security-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kenna-security-conventions.yml
- group: design
  href: https://artifacts.apis.io/kenna-security/lifecycle/kenna-security-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kenna-security-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://apidocs.kennasecurity.com/docs/getting-started-with-vulnerability-inference-v2
- group: operate
  href: https://artifacts.apis.io/kenna-security/changelog/kenna-security-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kenna-security-changelog.yml
- group: build
  href: https://artifacts.apis.io/kenna-security/packages/kenna-security-packages.yml
  title: ''
  type: Packages
  url: packages/kenna-security-packages.yml
- group: build
  href: https://artifacts.apis.io/kenna-security/cli/kenna-security-cli.yml
  title: ''
  type: CLI
  url: cli/kenna-security-cli.yml
- group: agent
  href: https://artifacts.apis.io/kenna-security/llms/kenna-security-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kenna-security-llms.txt
- group: auth
  href: https://artifacts.apis.io/kenna-security/security/kenna-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kenna-security-domain-security.yml
created: '2026-07-17'
description: 'Kenna Security is the risk-based vulnerability management platform now part of Cisco as Cisco Vulnerability Management. Founded in Chicago and acquired by Cisco in 2021, the platform ingests scanner, asset, and threat-intelligence data to prioritize vulnerabilities by real-world exploitability and business risk. It exposes a REST API (the Kenna / Cisco Vulnerability Management API) at api.kennasecurity.com covering assets, asset groups, applications, findings, fixes, vulnerabilities, vulnerability intelligence, connectors, data exports, dashboards, metrics, roles, and users. The API uses an X-Risk-Token API-key header over HTTPS, page-number pagination, and JSON payloads. Kenna also publishes a first-party open-source Scripting Toolkit on GitHub for building connectors and integrations. Sector: cybersecurity / vulnerability management.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kenna-security.png
json_schemas:
- name: 51612701083eea34cbeb0be66175b235566839e2376216d7ff4bab8b393d98fd_post_response_schema
  property_count: 0
  slug: kenna-security-51612701083eea34cbeb0be66175b235566839e2376216d7ff4bab8b393d98fd-post-response-schema
- name: application_get_response_schema
  property_count: 1
  slug: kenna-security-application-get-response-schema
- name: application_post_response_schema
  property_count: 1
  slug: kenna-security-application-post-response-schema
- name: application_put_response_schema
  property_count: 1
  slug: kenna-security-application-put-response-schema
- name: application_request_body_schema
  property_count: 1
  slug: kenna-security-application-request-body-schema
- name: application_update_request_body_schema
  property_count: 1
  slug: kenna-security-application-update-request-body-schema
- name: applications_findings_mttr_get_response_schema
  property_count: 3
  slug: kenna-security-applications-findings-mttr-get-response-schema
- name: applications_historical_vuln_counts_by_risk_level_schema
  property_count: 3
  slug: kenna-security-applications-historical-vuln-counts-by-risk-level-schema
- name: applications_vuln_mttr_get_response_schema
  property_count: 3
  slug: kenna-security-applications-vuln-mttr-get-response-schema
- name: asset_group_get_response_schema
  property_count: 20
  slug: kenna-security-asset-group-get-response-schema
- name: asset_group_post_response_schema
  property_count: 13
  slug: kenna-security-asset-group-post-response-schema
- name: asset_group_request_body_schema
  property_count: 3
  slug: kenna-security-asset-group-request-body-schema
- name: asset_groups_average_vuln_counts_by_risk_level_schema
  property_count: 3
  slug: kenna-security-asset-groups-average-vuln-counts-by-risk-level-schema
- name: asset_groups_findings_mttr_by_risk_level_get_response_schema
  property_count: 3
  slug: kenna-security-asset-groups-findings-mttr-by-risk-level-get-response-schema
- name: asset_groups_mttr_by_risk_level_schema
  property_count: 3
  slug: kenna-security-asset-groups-mttr-by-risk-level-schema
- name: asset_groups_risk_meter_scores_schema
  property_count: 3
  slug: kenna-security-asset-groups-risk-meter-scores-schema
- name: asset_groups_total_past_due_vulns_by_risk_level_schema
  property_count: 3
  slug: kenna-security-asset-groups-total-past-due-vulns-by-risk-level-schema
- name: asset_groups_vulns_by_due_date_schema
  property_count: 3
  slug: kenna-security-asset-groups-vulns-by-due-date-schema
- name: asset_request_body_schema
  property_count: 1
  slug: kenna-security-asset-request-body-schema
- name: asset_tags_schema
  property_count: 1
  slug: kenna-security-asset-tags-schema
- name: assets_bulk_request_body_schema
  property_count: 3
  slug: kenna-security-assets-bulk-request-body-schema
- name: assets_get_response_schema
  property_count: 32
  slug: kenna-security-assets-get-response-schema
- name: assets_zip_get_response_schema
  property_count: 2
  slug: kenna-security-assets-zip-get-response-schema
- name: connector_request_body_schema
  property_count: 7
  slug: kenna-security-connector-request-body-schema
- name: connector_run_status_schema
  property_count: 18
  slug: kenna-security-connector-run-status-schema
- name: connectors_get_response_schema
  property_count: 0
  slug: kenna-security-connectors-get-response-schema
- name: create_vulnerability_request_body_schema
  property_count: 23
  slug: kenna-security-create-vulnerability-request-body-schema
- name: custom_permissions_request_body_schema
  property_count: 1
  slug: kenna-security-custom-permissions-request-body-schema
- name: dashboard_group_get_response_schema
  property_count: 13
  slug: kenna-security-dashboard-group-get-response-schema
- name: dashboard_group_post_request_body_schema
  property_count: 1
  slug: kenna-security-dashboard-group-post-request-body-schema
- name: dashboard_group_put_request_body_schema
  property_count: 1
  slug: kenna-security-dashboard-group-put-request-body-schema
- name: dashboard_groups_get_response_schema
  property_count: 0
  slug: kenna-security-dashboard-groups-get-response-schema
- name: dashboard_groups_post_response_schema
  property_count: 0
  slug: kenna-security-dashboard-groups-post-response-schema
- name: exported_finding
  property_count: 19
  slug: kenna-security-export-get-finding-response-schema
- name: exported_vulnerability
  property_count: 43
  slug: kenna-security-export-get-vulnerability-response-schema
- name: export_settings_request_body_schema
  property_count: 52
  slug: kenna-security-export-settings-request-body-schema
- name: file_request_body_schema
  property_count: 3
  slug: kenna-security-file-request-body-schema
- name: file_upload_response_schema
  property_count: 3
  slug: kenna-security-file-upload-response-schema
- name: finding_get_response_schema
  property_count: 17
  slug: kenna-security-finding-get-response-schema
- name: finding_post_response_schema
  property_count: 17
  slug: kenna-security-finding-post-response-schema
- name: finding_put_request_body_schema
  property_count: 11
  slug: kenna-security-finding-put-request-body-schema
- name: finding_put_response_schema
  property_count: 17
  slug: kenna-security-finding-put-response-schema
- name: finding_request_body_schema
  property_count: 12
  slug: kenna-security-finding-request-body-schema
- name: findings_deleted_delete_response_schema
  property_count: 0
  slug: kenna-security-findings-deleted-delete-response-schema
- name: fix_get_response_schema
  property_count: 19
  slug: kenna-security-fix-get-response-schema
- name: fix_info_schema
  property_count: 19
  slug: kenna-security-fix-info-schema
- name: history_get_response_schema
  property_count: 0
  slug: kenna-security-history-get-response-schema
- name: id_put_response_schema
  property_count: 0
  slug: kenna-security-id-put-response-schema
- name: microsoft_vuln_inferenece_post_response_schema
  property_count: 0
  slug: kenna-security-microsoft-vuln-inferenece-post-response-schema
- name: odata_cve_response_schema
  property_count: 32
  slug: kenna-security-odata-cve-response-schema
- name: os_inference_response_schema
  property_count: 6
  slug: kenna-security-os-inference-response-schema
- name: page_metadata
  property_count: 1
  slug: kenna-security-page-metadata
- name: remediation_score_get_response_schema
  property_count: 1
  slug: kenna-security-remediation-score-get-response-schema
- name: role_get_response_schema
  property_count: 8
  slug: kenna-security-role-get-response-schema
- name: role_put_204_response_schema
  property_count: 7
  slug: kenna-security-role-put-204-response-schema
- name: role_request_body_schema
  property_count: 1
  slug: kenna-security-role-request-body-schema
- name: roles_get_response_schema
  property_count: 0
  slug: kenna-security-roles-get-response-schema
- name: service_now_fix_get_response_schema
  property_count: 9
  slug: kenna-security-service-now-fix-get-response-schema
- name: service_now_vulnerability_get_response_schema
  property_count: 22
  slug: kenna-security-service-now-vulnerability-get-response-schema
- name: show_top_fix_groups_schema
  property_count: 4
  slug: kenna-security-show-top-fix-groups-schema
- name: sla_adherence_get_response_schema
  property_count: 3
  slug: kenna-security-sla-adherence-get-response-schema
- name: stack_get_response_schema
  property_count: 4
  slug: kenna-security-stack-get-response-schema
- name: success_put_response_schema
  property_count: 1
  slug: kenna-security-success-put-response-schema
- name: success_run_get_response_schema
  property_count: 2
  slug: kenna-security-success-run-get-response-schema
- name: tags_get_response_schema
  property_count: 2
  slug: kenna-security-tags-get-response-schema
- name: update_request_body_schema
  property_count: 1
  slug: kenna-security-update-request-body-schema
- name: users_get_response_schema
  property_count: 11
  slug: kenna-security-users-get-response-schema
- name: users_post_request_body_schema
  property_count: 1
  slug: kenna-security-users-post-request-body-schema
- name: users_put_request_body_schema
  property_count: 1
  slug: kenna-security-users-put-request-body-schema
- name: v3_os_inference_response_schema
  property_count: 8
  slug: kenna-security-v3-os-inference-response-schema
- name: vulnerability_definition_schema
  property_count: 48
  slug: kenna-security-vulnerability-definition-schema
- name: vulnerability_definition_with_mitre_attack_schema
  property_count: 49
  slug: kenna-security-vulnerability-definition-with-mitre-attack-schema
- name: vulnerability_densities_get_response_schema
  property_count: 3
  slug: kenna-security-vulnerability-densities-get-response-schema
- name: vulnerability_get_response_schema
  property_count: 41
  slug: kenna-security-vulnerability-get-response-schema
- name: windows_os_inference_request_body_schema
  property_count: 0
  slug: kenna-security-windows-os-inference-request-body-schema
jsonld:
- class_count: 116
  name: Kenna Security Context
  property_count: 349
  slug: kenna-security-context
layout: provider
modified: '2026-08-19'
name: Kenna Security
nav: Providers
network: true
overview: 'Kenna Security publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 29 APIs, including APPLICATION REPORTING API, APPLICATIONS API, ASSET GROUP REPORTING API, and 26 more. Tagged areas include Company, Cybersecurity, Vulnerability Management, Risk-Based Prioritization, and Threat Intelligence.


  The Kenna Security catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kenna Security''s developer surface includes documentation, API reference, getting-started guide, changelog, engineering blog, support, authentication, and 27 more developer resources.'
plans:
- name: Kenna Security Plans Pricing
  plan_count: 0
  slug: kenna-security-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 1
  name: Kenna Security Rate Limits
  slug: kenna-security-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Kenna Security API Rules
  rule_count: 56
  severity_counts:
    error: 36
    hint: 0
    info: 4
    warn: 16
  slug: kenna-security-rules
score:
  band: developing
  composite: 46.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.85
  coverage:
    artifact_dirs: 38
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 79.7
    developer_ergonomics: 51.7
    discoverability: 73.2
    operational_transparency: 59.5
  previous_composite: 46.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 28
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kenna-security/kenna-security-2026-07-25T223615.png
security:
- kind: authentication
  name: Kenna Security Authentication
  slug: kenna-security-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Kenna Security Domain Security
  slug: kenna-security-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: export-data
  slug: kenna-security-export-data
  url: https://artifacts.apis.io/kenna-security/skills/kenna-security-export-data.md
- name: triage-vulnerabilities
  slug: kenna-security-triage-vulnerabilities
  url: https://artifacts.apis.io/kenna-security/skills/kenna-security-triage-vulnerabilities.md
slug: kenna-security
tags:
- Company
- Cybersecurity
- Vulnerability Management
- Risk-Based Prioritization
- Threat Intelligence
- Security
- Cisco
- REST API
website: https://www.kennasecurity.com
---
