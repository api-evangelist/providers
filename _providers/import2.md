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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
  score: 29.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://www.import2.com/api/v2.1
  baseurl_source: declared
  description: Create and manage data migration (import) jobs.
  name: Import2 Imports API
  slug: import2-imports-api
- baseURL: https://www.import2.com/api/v2.1
  baseurl_source: declared
  description: Supported source and destination migration tools.
  name: Import2 Tools API
  slug: import2-tools-api
artifact_total: 11
collections:
- collection_type: open
  name: Import2 Imports API
  slug: open-import2-imports-api
- collection_type: open
  name: Import2 Imports Tools API
  slug: open-import2-tools-api
common:
- group: other
  href: https://artifacts.apis.io/import2/overlays/import2-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/import2-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.import2.com
- group: start
  title: ''
  type: Portal
  url: https://partners.import2.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.import2.com/
- group: docs
  title: ''
  type: APIReference
  url: https://import2.github.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.import2.com/how-it-works
- group: operate
  title: ''
  type: Support
  url: https://help.import2.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.import2.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.import2.com/session/new
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.import2.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.import2.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/import2
- group: auth
  href: https://artifacts.apis.io/import2/authentication/import2-authentication.yml
  title: ''
  type: Authentication
  url: authentication/import2-authentication.yml
- group: design
  href: https://artifacts.apis.io/import2/errors/import2-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/import2-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/import2/rate-limits/import2-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/import2-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/import2/lifecycle/import2-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/import2-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/import2/conventions/import2-conventions.yml
  title: ''
  type: Conventions
  url: conventions/import2-conventions.yml
- group: design
  href: https://artifacts.apis.io/import2/data-model/import2-data-model.yml
  title: ''
  type: DataModel
  url: data-model/import2-data-model.yml
- group: start
  href: https://artifacts.apis.io/import2/sandbox/import2-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/import2-sandbox.yml
- group: design
  href: https://artifacts.apis.io/import2/conformance/import2-conformance.yml
  title: ''
  type: Conformance
  url: conformance/import2-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.import2.com/
- group: auth
  href: https://artifacts.apis.io/import2/security/import2-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/import2-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/import2/security/import2-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/import2-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/import2/mcp/import2-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/import2-mcp.yml
- group: agent
  href: https://artifacts.apis.io/import2/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/import2/llms/import2-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/import2-llms.txt
- group: other
  href: https://artifacts.apis.io/import2/compliance/import2-compliance.yml
  title: ''
  type: Attestations
  url: compliance/import2-compliance.yml
created: '2026-07-17'
description: Import2 is a fully automated data-migration platform that moves customer data between SaaS applications — CRM, helpdesk, and project-management tools — without CSV exports or custom development. Users connect a source and destination app and Import2 moves records, custom fields, pipelines, and deal stages directly over each app's API, processing data in real time on a temporary machine that is destroyed after the migration. It supports 50+ tools (Salesforce, HubSpot, Zendesk, Pipedrive, Asana, Monday.com, Jira and more) and offers a free sample migration before a full run. Import2 also exposes a partner/vendor API (v2.1) so SaaS vendors can create and track automated migrations programmatically, plus sibling tools ViaCSV and MyCRMBackup.
image: https://cdn.prod.website-files.com/698e5a4787478ca03bb07614/699307813937eab1c0993d3d_webclip.png
layout: provider
modified: '2026-07-19'
name: Import2
nav: Providers
network: true
overview: 'Import2 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Imports API and Tools API. Tagged areas include Company, Data Migration, Data Integration, CRM, and Help Desk.


  The Import2 catalog on APIs.io includes 1 Spectral governance ruleset.


  Import2''s developer surface includes developer portal, documentation, API reference, getting-started guide, support, pricing, signup flow, and 20 more developer resources.'
random_paper: 37
rate_limits:
- limit_count: 1
  name: Import2 Rate Limits
  slug: import2-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Import2 API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: import2-rules
score:
  band: thin
  composite: 38.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.54
  coverage:
    artifact_dirs: 27
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 15.9
    developer_ergonomics: 62.2
    discoverability: 73.2
    operational_transparency: 23.8
  previous_composite: 38.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 100.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/import2/import2-2026-07-25T222154.png
security:
- kind: authentication
  name: Import2 Authentication
  slug: import2-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Import2 Domain Security
  slug: import2-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Import2 Trust Center
  slug: import2-trust-center
  summary_line: SOC 2 Type II, GDPR, CCPA
skill_count: 2
skills:
- name: Check Import2 migration status
  slug: import2-check-migration-status
  url: https://artifacts.apis.io/import2/skills/import2-check-migration-status.md
- name: Run an Import2 data migration
  slug: import2-run-migration
  url: https://artifacts.apis.io/import2/skills/import2-run-migration.md
slug: import2
tags:
- Company
- Data Migration
- Data Integration
- CRM
- Help Desk
- Software-as-a-Service
- Migration
- Onboarding
website: https://www.import2.com
---
