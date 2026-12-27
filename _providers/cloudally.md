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
  - '{''url'': ''https://www.cloudally.com'', ''status'': 301, ''note'': ''declared website redirects to https://cybersecurity.opentext.com/legacy/cloudally/ — a different registrable domain (cloudally.com -> opentext.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: true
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
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 98
  human_in_the_loop: 0
  name: CloudAlly Agentic Access
  operation_count: 141
  slug: cloudally-agentic-access
  summary_line: 141 operations · 98 acting
api_count: 1
apis:
- baseURL: https://api.cloudally.com
  baseurl_source: declared
  description: Authorization endpoint.
  name: CloudAlly API Authorization API
  slug: cloudally-api-authorization-api
- baseURL: https://api.cloudally.com
  baseurl_source: declared
  description: Endpoint for a backup tasks activation and management.
  name: CloudAlly Backup management API
  slug: cloudally-backup-management-api
- baseURL: https://api.cloudally.com
  baseurl_source: declared
  description: Endpoint for billing.
  name: CloudAlly Billing management API
  slug: cloudally-billing-management-api
- baseURL: https://api.cloudally.com
  baseurl_source: declared
  description: Endpoint for a backup tasks activation and management for distributors.
  name: CloudAlly Distributor Backup management API
  slug: cloudally-distributor-backup-management-api
- baseURL: https://api.cloudally.com
  baseurl_source: declared
  description: Endpoint for partner related requests.
  name: CloudAlly Partner Portal API
  slug: cloudally-partner-portal-api
- baseURL: https://api.cloudally.com
  baseurl_source: declared
  description: Endpoint for a backup tasks activation and management for resellers.
  name: CloudAlly Reseller Backup management API
  slug: cloudally-reseller-backup-management-api
- baseURL: https://api.cloudally.com
  baseurl_source: declared
  description: Endpoint for Cloudally account activity.
  name: CloudAlly Restore & Download API
  slug: cloudally-restore-download-api
- baseURL: https://api.cloudally.com
  baseurl_source: declared
  description: Endpoint for Cloudally user management.
  name: CloudAlly User management API
  slug: cloudally-user-management-api
artifact_total: 27
collections:
- collection_type: open
  name: CloudAlly Authentication API
  slug: open-cloudally-authentication-api
- collection_type: open
  name: CloudAlly Authentication Backups API
  slug: open-cloudally-backups-api
- collection_type: open
  name: CloudAlly Authentication Billing API
  slug: open-cloudally-billing-api
- collection_type: open
  name: CloudAlly Authentication Partners API
  slug: open-cloudally-partners-api
- collection_type: open
  name: CloudAlly Authentication Restore API
  slug: open-cloudally-restore-api
- collection_type: open
  name: CloudAlly Authentication Tasks API
  slug: open-cloudally-tasks-api
- collection_type: open
  name: CloudAlly Authentication Users API
  slug: open-cloudally-users-api
- collection_type: open
  name: CloudAlly API
  slug: open-cloudally
common:
- group: commercial
  href: https://artifacts.apis.io/cloudally/plans/cloudally-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cloudally-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cloudally/rate-limits/cloudally-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cloudally-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cloudally/finops/cloudally-finops.yml
  title: ''
  type: FinOps
  url: finops/cloudally-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://cybersecurity.opentext.com/blog/
- group: other
  href: https://artifacts.apis.io/cloudally/capabilities/cloudally-capability-edges.yml
  title: CloudAlly Business Capability Map
  type: CapabilityMap
  url: capabilities/cloudally-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cloudally/agentic-access/cloudally-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cloudally-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cloudally/security/cloudally-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cloudally-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cloudally/security/cloudally-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudally-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cloudally/authentication/cloudally-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cloudally-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cloudally
- group: company
  title: ''
  type: Website
  url: https://www.cloudally.com
- group: docs
  title: ''
  type: Documentation
  url: https://api.cloudally.com/documentation
- group: operate
  title: ''
  type: Support
  url: https://support.cloudally.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cloudally.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cloudally.com/privacy-policy/
- group: other
  title: ''
  type: ParentCompany
  url: https://cybersecurity.opentext.com/legacy/cloudally/
- group: docs
  href: https://artifacts.apis.io/cloudally/json-schema/cloudally-backup-task-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/cloudally-backup-task-schema.json
- group: design
  href: https://artifacts.apis.io/cloudally/json-ld/cloudally-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/cloudally-context.jsonld
- group: design
  href: https://artifacts.apis.io/cloudally/rules/cloudally-rules.yml
  title: ''
  type: Spectral
  url: rules/cloudally-rules.yml
- group: commercial
  href: https://artifacts.apis.io/cloudally/terms/cloudally-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cloudally-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cloudally/privacy/cloudally-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cloudally-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cloudally/compliance/cloudally-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cloudally-compliance.yml
created: '2026-03-27'
description: CloudAlly (now part of OpenText Cybersecurity) is a SaaS backup and recovery service that protects business data in Microsoft 365, Google Workspace, Salesforce, Box, Dropbox, SharePoint, and OneDrive. The platform offers automated daily backups, point-in-time restore, cross-user restore, granular search, and partner-portal multitenancy features. Beyond the web console, CloudAlly exposes a REST API at api.cloudally.com that lets administrators and partners automate backup-task management, restore/download requests, user provisioning, partner-portal operations, and billing reporting.
finops:
- has_sources: false
  method: generated
  name: CloudAlly Finops
  primary_unit: request
  service_category: API
  slug: cloudally-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cloudally.png
json_schemas:
- name: CloudAlly Backup Task
  property_count: 8
  slug: cloudally-backup-task
jsonld:
- class_count: 4
  name: Cloudally Context
  property_count: 8
  slug: cloudally-context
layout: provider
modified: '2026-10-06'
name: CloudAlly
nav: Providers
network: true
overview: 'CloudAlly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including API Authorization API, Backup management API, Billing management API, and 5 more. Tagged areas include Backup, Box, Data Protection, Disaster Recovery, and Dropbox.


  The CloudAlly catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  CloudAlly''s developer surface includes engineering blog, authentication, documentation, support, and 18 more developer resources.'
plans:
- name: CloudAlly Plans Pricing
  plan_count: 3
  slug: cloudally-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 5
  name: CloudAlly Rate Limits
  slug: cloudally-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: CloudAlly — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: cloudally-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: CloudAlly API Rules
  rule_count: 6
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 2
  slug: cloudally-rules
score:
  band: thin
  composite: 35.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.52
  coverage:
    artifact_dirs: 21
    catalog_earned: 52.5
    catalog_earned_first_party: 0.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 64.4
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 35.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cloudally/cloudally-2026-06-20T174540.png
security:
- kind: authentication
  name: CloudAlly Authentication
  slug: cloudally-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: CloudAlly Domain Security
  slug: cloudally-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: CloudAlly Trust Center
  slug: cloudally-trust-center
  summary_line: ISO 27001, HIPAA, GDPR
slug: cloudally
tags:
- Backup
- Box
- Data Protection
- Disaster Recovery
- Dropbox
- Google Workspace
- Microsoft 365
- Open Text
- SaaS Backup
- Salesforce
website: https://www.cloudally.com
---
