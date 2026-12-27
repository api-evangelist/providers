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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 174
  human_in_the_loop: 12
  name: Elastio Agentic Access
  operation_count: 502
  slug: elastio-agentic-access
  summary_line: 502 operations · 174 acting · 12 human-in-the-loop
api_count: 1
apis:
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: CRUD endpoints for Account Groups.
  name: Elastio Account Groups API
  slug: elastio-account-groups-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: Tenant AI provider credentials
  name: Elastio AI Provider Credentials API
  slug: elastio-ai-provider-credentials-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: Alert rules and notification management.
  name: Elastio Alerts API
  slug: elastio-alerts-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: Cloud accounts that own inventoried assets.
  name: Elastio Asset Accounts API
  slug: elastio-asset-accounts-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: Protected assets, their recovery points, hunts and health.
  name: Elastio Assets API
  slug: elastio-assets-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: Endpoints for retrieving and filtering audit logs.
  name: Elastio Audit Logs API
  slug: elastio-audit-logs-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: Connected Microsoft Azure subscriptions.
  name: Elastio Azure Subscriptions API
  slug: elastio-azure-subscriptions-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: Backup and recovery point operations.
  name: Elastio Backup API
  slug: elastio-backup-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: Usage and billing information.
  name: Elastio Billing API
  slug: elastio-billing-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: Compliance summaries for frameworks Elastio reports on.
  name: Elastio Compliance API
  slug: elastio-compliance-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: Hunts you define with your own hunt rules, and their results.
  name: Elastio Custom Hunts API
  slug: elastio-custom-hunts-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: Coverage and usage views over your assets and hunt results.
  name: Elastio Data API
  slug: elastio-data-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: Sensitive data and exposed credential discovery.
  name: Elastio Data Classification API
  slug: elastio-data-classification-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: Monitored databases, their Database Connectors and declared limits, and what was found.
  name: Elastio Database Monitoring API
  slug: elastio-database-monitoring-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: Connect and manage AWS accounts, networking, and Cloud Connector deployments for your tenant.
  name: Elastio Deployments API
  slug: elastio-deployments-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: AWS Elastic Disaster Recovery (DRS) integration.
  name: Elastio DRS API
  slug: elastio-drs-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: Opt-in early access features for your tenant.
  name: Elastio Early Access API
  slug: elastio-early-access-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: EQL reporting, natural-language drafts, and custom schedules.
  name: Elastio EQL API
  slug: elastio-eql-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: Per-asset evidence envelope and fleet-wide evidence ledger
  name: Elastio Evidence API
  slug: elastio-evidence-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: Unified findings across Hunt, Pursuit, violations and data classification.
  name: Elastio Findings API
  slug: elastio-findings-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: Connected Google Cloud projects.
  name: Elastio GCP Projects API
  slug: elastio-gcp-projects-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: Amazon GuardDuty findings ingestion.
  name: Elastio Guard Duty API
  slug: elastio-guardduty-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: Rules that tell Hunt what to look for, including YARA rules.
  name: Elastio Hunt Rules API
  slug: elastio-hunt-rules-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: IBM Cloud connections.
  name: Elastio IBM API
  slug: elastio-ibm-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: Incident episodes that group related findings for response.
  name: Elastio Incidents API
  slug: elastio-incidents-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: Inventory summaries across connected accounts.
  name: Elastio Inventory API
  slug: elastio-inventory-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: Operational issues that need attention.
  name: Elastio Issues API
  slug: elastio-issues-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: 'Long-running jobs: hunts, investigations, deployments and Cloud Connector activity.'
  name: Elastio Jobs API
  slug: elastio-jobs-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: Tenant license keys
  name: Elastio Licenses API
  slug: elastio-licenses-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: Accounts for on-premises OVA (VMware) deployments.
  name: Elastio OVA Accounts API
  slug: elastio-ova-accounts-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: Endpoints to manage personal access tokens (tenant admin only)
  name: Elastio Personal Access Tokens API
  slug: elastio-personal-access-tokens-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: Subscription plan details.
  name: Elastio Plan API
  slug: elastio-plan-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: Protection, hunt and investigation policies.
  name: Elastio Policies API
  slug: elastio-policies-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: Which assets a policy currently covers.
  name: Elastio Policy Membership API
  slug: elastio-policy-membership-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: Schedules attached to policies.
  name: Elastio Policy Schedules API
  slug: elastio-policy-schedules-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: 'Cloud configuration checks: compliance checks against your AWS resources.'
  name: Elastio Posture API
  slug: elastio-posture-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: Pursuit investigates copies of your systems off-host for evidence of compromise.
  name: Elastio Pursuit API
  slug: elastio-pursuit-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: Investigations Pursuit has run on an asset.
  name: Elastio Pursuit Scans API
  slug: elastio-pursuit-scans-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: A summary of ransomware findings across your assets.
  name: Elastio Ransomware API
  slug: elastio-ransomware-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: Recovery readiness analytics.
  name: Elastio Recovery Analytics API
  slug: elastio-recovery-analytics-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: Estate-wide recovery verdict summary and per-asset verdicts
  name: Elastio Recovery Verdict API
  slug: elastio-recovery-verdict-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: Scheduled report generation.
  name: Elastio Report Schedules API
  slug: elastio-report-schedules-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: Generate, list, fetch, and delete reports.
  name: Elastio Reports API
  slug: elastio-reports-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: Program snapshot, trend, and version commits
  name: Elastio Resilience Program API
  slug: elastio-resilience-program-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: CRUD endpoints for Roles and role assignments.
  name: Elastio Roles API
  slug: elastio-roles-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: Each hunt or investigation run, the backups it covered, and what it found.
  name: Elastio Scan Jobs API
  slug: elastio-scan-jobs-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: Start a hunt or a Pursuit investigation on an asset or recovery point.
  name: Elastio Scans API
  slug: elastio-scans-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: Typed and unified search across every asset Elastio inventories.
  name: Elastio Search API
  slug: elastio-search-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: Security metrics and trend history.
  name: Elastio Security Metrics API
  slug: elastio-security-metrics-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: Slack workspace connection and channel routing.
  name: Elastio Slack API
  slug: elastio-slack-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: Splunk HTTP Event Collector integration.
  name: Elastio Splunk API
  slug: elastio-splunk-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: Liveness and service status for the Elastio API.
  name: Elastio System API
  slug: elastio-system-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: Operational event catalog
  name: Elastio System Events API
  slug: elastio-system-events-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: Policies for system events and unprotected assets
  name: Elastio System Policies API
  slug: elastio-system-policies-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: Cloud resource tags discovered on inventoried assets.
  name: Elastio Tags API
  slug: elastio-tags-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: Tenant-level configuration
  name: Elastio Tenant Settings API
  slug: elastio-tenant-settings-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: Ransomware, malware, encrypted files, and corrupted files that Hunt found, and how to suppress them.
  name: Elastio Threats API
  slug: elastio-threats-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: CRUD endpoints for User Groups.
  name: Elastio User Groups API
  slug: elastio-user-groups-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: Operations that create, read, update or disable Users.
  name: Elastio Users API
  slug: elastio-users-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: Endpoints to manage vaults
  name: Elastio Vault API
  slug: elastio-vault-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: Policy and posture violations raised against assets.
  name: Elastio Violations API
  slug: elastio-violations-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: VirusTotal integration and file report lookup.
  name: Elastio Virus Total API
  slug: elastio-virustotal-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: Outbound webhook configuration and delivery tracking.
  name: Elastio Webhooks API
  slug: elastio-webhooks-api
- baseURL_template: https://{tenant}.app.elastio.com
  baseurl_source: spec_template
  description: 'Wiz incoming channel: receives alert and asset events from Wiz.'
  name: Elastio Wiz API
  slug: elastio-wiz-api
artifact_total: 72
common:
- group: other
  href: https://artifacts.apis.io/elastio/capabilities/elastio-capability-edges.yml
  title: Elastio Business Capability Map
  type: CapabilityMap
  url: capabilities/elastio-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/elastio/agentic-access/elastio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/elastio-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/elastio/rules/elastio-rules.yml
  title: ''
  type: Spectral
  url: rules/elastio-rules.yml
- group: design
  href: https://artifacts.apis.io/elastio/json-ld/elastio-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/elastio-context.jsonld
- group: design
  href: https://artifacts.apis.io/elastio/vocabulary/elastio-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/elastio-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/elastio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/elastio/data-model/elastio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/elastio-data-model.yml
- group: operate
  href: https://artifacts.apis.io/elastio/changelog/elastio-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/elastio-changelog.yml
- group: design
  href: https://artifacts.apis.io/elastio/conventions/elastio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/elastio-conventions.yml
- group: auth
  href: https://artifacts.apis.io/elastio/authentication/elastio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/elastio-authentication.yml
- group: operate
  href: https://artifacts.apis.io/elastio/lifecycle/elastio-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/elastio-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/elastio/lifecycle/elastio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/elastio-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/elastio/errors/elastio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/elastio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/elastio/conformance/elastio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/elastio-conformance.yml
- group: agent
  href: https://artifacts.apis.io/elastio/llms/elastio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/elastio-llms.txt
- group: agent
  href: https://artifacts.apis.io/elastio/well-known/elastio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/elastio-well-known.yml
- group: other
  href: https://artifacts.apis.io/elastio/hosts/elastio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/elastio-hosts.yml
- group: other
  href: https://artifacts.apis.io/elastio/vendors/elastio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/elastio-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.elastio.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://elastio.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://elastio.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://elastio.com/company/newsroom
- group: other
  title: ''
  type: Leadership
  url: https://elastio.com/company/leadership
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/elastio
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.elastio.com/api/changelog/
- group: company
  title: ''
  type: Blog
  url: https://elastio.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.elastio.com/api/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://developer.elastio.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.elastio.com/reference/
- group: auth
  href: https://artifacts.apis.io/elastio/security/elastio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elastio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://elastio.com/
created: '2026-11-30'
description: Elastio provides agentic compromise investigation and recovery solutions, helping enterprises detect ransomware, malware, and data corruption across cloud and on‑premises environments. Their platform combines AI‑driven detection, forensic investigation, and guided recovery to uncover attacker footholds, assess damage, and restore clean data. Elastio serves customers on AWS, Azure, GCP, IBM Cloud, and VMware, offering products such as Elastio Pursuit, Elastio Hunt, and Data Classification, alongside integrations with leading backup and storage vendors.
image: https://elastio.com/og/index.png
jsonld:
- class_count: 120
  name: Elastio Context
  property_count: 207
  slug: elastio-context
layout: provider
modified: '2026-11-30'
name: Elastio
nav: Providers
network: true
overview: 'Elastio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 64 APIs, including Account Groups API, AI Provider Credentials API, Alerts API, and 61 more. Tagged areas include Company, Security, Ransomware, Backup, and Cloud.


  The Elastio catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Elastio''s developer surface includes changelog, authentication, support, pricing, engineering blog, getting-started guide, documentation, and 24 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Elastio API Rules
  rule_count: 66
  severity_counts:
    error: 41
    hint: 0
    info: 4
    warn: 21
  slug: elastio-rules
score:
  band: developing
  composite: 42.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 41.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.69
  coverage:
    artifact_dirs: 26
    catalog_earned: 43.8
    catalog_earned_first_party: 0.0
    catalog_gap: 71.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 67.9
    developer_ergonomics: 48.3
    discoverability: 58.9
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 64
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: Elastio Authentication
  slug: elastio-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Elastio Domain Security
  slug: elastio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: elastio-create-alert
  slug: elastio-create-alert
  url: https://artifacts.apis.io/elastio/skills/elastio-create-alert.md
- name: elastio-create-role
  slug: elastio-create-role
  url: https://artifacts.apis.io/elastio/skills/elastio-create-role.md
- name: elastio-create-user-and-assign-role
  slug: elastio-create-user-and-assign-role
  url: https://artifacts.apis.io/elastio/skills/elastio-create-user-and-assign-role.md
slug: elastio
tags:
- Company
- Security
- Ransomware
- Backup
- Cloud
website: https://elastio.com/
---
