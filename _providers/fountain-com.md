---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: three_quarters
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 0
  name: Fountain Agentic Access
  operation_count: 44
  slug: fountain-com-agentic-access
  summary_line: 44 operations · 26 acting
api_count: 1
apis:
- baseURL: https://api.fountain.com/v2
  baseurl_source: declared
  description: Manage applicants moving through hiring funnels.
  name: Fountain Applicants API
  slug: fountain-com-applicants-api
- baseURL: https://api.fountain.com/v2
  baseurl_source: declared
  description: Manage secure applicant documents.
  name: Fountain Documents API
  slug: fountain-com-documents-api
- baseURL: https://api.fountain.com/v2
  baseurl_source: declared
  description: Assign and manage labels on applicants and stages.
  name: Fountain Labels API
  slug: fountain-com-labels-api
- baseURL: https://api.fountain.com/v2
  baseurl_source: declared
  description: Manage openings (funnels) - the hiring workflows.
  name: Fountain Openings API
  slug: fountain-com-openings-api
- baseURL: https://api.fountain.com/v2
  baseurl_source: declared
  description: Manage the job positions applicants are hired into.
  name: Fountain Positions API
  slug: fountain-com-positions-api
- baseURL: https://api.fountain.com/v2
  baseurl_source: declared
  description: Manage interview / calendar slots and bookings.
  name: Fountain Scheduling API
  slug: fountain-com-scheduling-api
- baseURL: https://api.fountain.com/v2
  baseurl_source: declared
  description: Retrieve stages and their available scheduling slots.
  name: Fountain Stages API
  slug: fountain-com-stages-api
- baseURL: https://api.fountain.com/v2
  baseurl_source: declared
  description: Manage webhook settings for hiring event notifications.
  name: Fountain Webhooks API
  slug: fountain-com-webhooks-api
- baseURL: https://api.fountain.com/v2
  baseurl_source: declared
  description: Manage post-hire workers.
  name: Fountain Workers API
  slug: fountain-com-workers-api
- description: REST API for the Fountain Hire product, covering applicants (create, retrieve, update, delete, list, latest applicant, duplicate detection, notes, labels, file uploads, transitions, bulk advance, bulk
  name: Fountain Hire API v2
  slug: hire-api
- description: Post-hire REST API covering worker profiles (activation and deactivation), employment records, document submissions, I-9 verification processing, attendance, shift creation and assignment, demands, al
  name: Fountain Worker API
  slug: worker-api
artifact_total: 52
collections:
- collection_type: open
  name: Fountain Developer API (Hire API v2) Applicants API
  slug: open-fountain-com-applicants-api
- collection_type: open
  name: Fountain Developer API (Hire API v2) Applicants Documents API
  slug: open-fountain-com-documents-api
- collection_type: open
  name: Fountain Developer API (Hire API v2) Applicants Labels API
  slug: open-fountain-com-labels-api
- collection_type: open
  name: Fountain Developer API (Hire API v2) Applicants Openings API
  slug: open-fountain-com-openings-api
- collection_type: open
  name: Fountain Developer API (Hire API v2) Applicants Positions API
  slug: open-fountain-com-positions-api
- collection_type: open
  name: Fountain Developer API (Hire API v2) Applicants Scheduling API
  slug: open-fountain-com-scheduling-api
- collection_type: open
  name: Fountain Developer API (Hire API v2) Applicants Stages API
  slug: open-fountain-com-stages-api
- collection_type: open
  name: Fountain Developer API (Hire API v2) Applicants Webhooks API
  slug: open-fountain-com-webhooks-api
- collection_type: open
  name: Fountain Developer API (Hire API v2) Applicants Workers API
  slug: open-fountain-com-workers-api
- collection_type: open
  name: Fountain Developer API (Hire API v2)
  slug: open-fountain-com
common:
- group: design
  href: https://artifacts.apis.io/fountain-com/conventions/fountain-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fountain-com-conventions.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.fountain.com
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.fountain.com/reference/get_api-servicetodo-taskflows-count
- group: auth
  href: https://artifacts.apis.io/fountain-com/well-known/fountain-com-trust-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fountain-com-trust-security.txt
- group: auth
  href: https://artifacts.apis.io/fountain-com/well-known/fountain-com-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fountain-com-support-security.txt
- group: design
  href: https://artifacts.apis.io/fountain-com/rules/fountain-com-rules.yml
  title: ''
  type: Spectral
  url: rules/fountain-com-rules.yml
- group: design
  href: https://artifacts.apis.io/fountain-com/json-ld/fountain-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fountain-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/fountain-com/vocabulary/fountain-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fountain-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fountain-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fountain-com/data-model/fountain-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fountain-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/fountain-com/errors/fountain-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fountain-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fountain-com/conformance/fountain-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fountain-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fountain-com/llms/fountain-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fountain-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/fountain-com/mcp/fountain-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fountain-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/fountain-com/well-known/fountain-com-services-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fountain-com-services-security.txt
- group: auth
  href: https://artifacts.apis.io/fountain-com/well-known/fountain-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fountain-com-security.txt
- group: auth
  href: https://artifacts.apis.io/fountain-com/well-known/fountain-com-fountain-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fountain-com-fountain-security.txt
- group: auth
  href: https://artifacts.apis.io/fountain-com/well-known/fountain-com-employer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fountain-com-employer-security.txt
- group: auth
  href: https://artifacts.apis.io/fountain-com/well-known/fountain-com-ebook-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fountain-com-ebook-security.txt
- group: auth
  href: https://artifacts.apis.io/fountain-com/well-known/fountain-com-cue-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fountain-com-cue-security.txt
- group: auth
  href: https://artifacts.apis.io/fountain-com/well-known/fountain-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fountain-com-app-security.txt
- group: auth
  href: https://artifacts.apis.io/fountain-com/well-known/fountain-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fountain-com-api-security.txt
- group: auth
  href: https://artifacts.apis.io/fountain-com/well-known/fountain-com-alternatives-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fountain-com-alternatives-security.txt
- group: auth
  href: https://artifacts.apis.io/fountain-com/well-known/fountain-com-academy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fountain-com-academy-security.txt
- group: agent
  href: https://artifacts.apis.io/fountain-com/well-known/fountain-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fountain-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/fountain-com/hosts/fountain-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fountain-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/fountain-com/integrations/fountain-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/fountain-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/fountain-com/vendors/fountain-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fountain-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.fountain.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://community.fountain.com/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://support.fountain.com/en/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fountain.com/
- group: auth
  title: ''
  type: Security
  url: https://www.fountain.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fountain.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.fountain.com/newsroom
- group: start
  title: ''
  type: Login
  url: https://community.fountain.com/sign-in
- group: company
  title: ''
  type: Blog
  url: https://www.fountain.com/blog
- group: other
  href: https://artifacts.apis.io/fountain-com/capabilities/fountain-com-capability-edges.yml
  title: Fountain Business Capability Map
  type: CapabilityMap
  url: capabilities/fountain-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fountain-com/agentic-access/fountain-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fountain-com-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fountain-com/security/fountain-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fountain-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fountain-com/security/fountain-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fountain-com-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fountain-com/authentication/fountain-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fountain-com-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fountaininc
- group: company
  title: ''
  type: Website
  url: https://www.fountain.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.fountain.com/reference
- group: commercial
  href: https://artifacts.apis.io/fountain-com/plans/fountain-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fountain-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fountain-com/rate-limits/fountain-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fountain-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fountain-com/finops/fountain-com-finops.yml
  title: ''
  type: FinOps
  url: finops/fountain-com-finops.yml
created: '2026-07-01'
description: Fountain is a high-volume, frontline hourly hiring and workforce management platform used by enterprises to source, screen, schedule, and hire large numbers of hourly workers. The Fountain Developer API (Hire API v2) lets customers programmatically manage applicants, openings, positions, stages, labels, documents, scheduling slots, and webhooks across their hiring funnels.
finops:
- has_sources: true
  method: generated
  name: Fountain Finops
  primary_unit: ''
  service_category: Human Resources
  slug: fountain-com-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fountain-com.png
json_schemas:
- name: ApplicantCreate
  property_count: 5
  slug: fountain-com-applicant-create
- name: ApplicantList
  property_count: 2
  slug: fountain-com-applicant-list
- name: Applicant
  property_count: 10
  slug: fountain-com-applicant
- name: ApplicantUpdate
  property_count: 4
  slug: fountain-com-applicant-update
- name: DocumentList
  property_count: 1
  slug: fountain-com-document-list
- name: LabelList
  property_count: 1
  slug: fountain-com-label-list
- name: OpeningList
  property_count: 2
  slug: fountain-com-opening-list
- name: Opening
  property_count: 6
  slug: fountain-com-opening
- name: PositionList
  property_count: 2
  slug: fountain-com-position-list
- name: Position
  property_count: 3
  slug: fountain-com-position
- name: SlotList
  property_count: 1
  slug: fountain-com-slot-list
- name: Slot
  property_count: 7
  slug: fountain-com-slot
- name: StageList
  property_count: 1
  slug: fountain-com-stage-list
- name: Stage
  property_count: 4
  slug: fountain-com-stage
- name: WebhookSettingList
  property_count: 1
  slug: fountain-com-webhook-setting-list
- name: WebhookSetting
  property_count: 5
  slug: fountain-com-webhook-setting
- name: WorkerList
  property_count: 2
  slug: fountain-com-worker-list
- name: Worker
  property_count: 6
  slug: fountain-com-worker
jsonld:
- class_count: 22
  name: Fountain Com Context
  property_count: 40
  slug: fountain-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.fountain.com over HTTP; 166 tools listed.
  name: Fountain MCP Server
  slug: fountain-com
modified: '2026-10-06'
name: Fountain
nav: Providers
network: true
overview: 'Fountain publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Applicants API, Documents API, Labels API, and 8 more. Tagged areas include Hiring, Recruiting, Applicant Tracking, Frontline Hiring, and Hourly Workforce.


  The Fountain catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fountain''s developer surface includes getting-started guide, support, engineering blog, authentication, documentation, and 43 more developer resources.'
plans:
- name: Fountain Plans Pricing
  plan_count: 4
  slug: fountain-com-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 1
  name: Fountain Rate Limits
  slug: fountain-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Fountain API Rules
  rule_count: 65
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 2
  slug: fountain-com-rules
score:
  band: developing
  composite: 53.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.69
      facet: regulatory
      mean: 18.8
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.06
  coverage:
    artifact_dirs: 31
    catalog_earned: 73.8
    catalog_earned_first_party: 8.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 63.1
    developer_ergonomics: 47.1
    discoverability: 86.7
    operational_transparency: 50.0
  previous_composite: 53.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fountain-com/fountain-com-2026-07-25T215044.png
security:
- kind: authentication
  name: Fountain Authentication
  slug: fountain-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Fountain Domain Security
  slug: fountain-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Fountain Vulnerability Disclosure
  slug: fountain-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: fountain-com-advance-new-applicant
  slug: fountain-com-advance-new-applicant
  url: https://artifacts.apis.io/fountain-com/skills/fountain-com-advance-new-applicant.md
- name: fountain-com-manage-workers
  slug: fountain-com-manage-workers
  url: https://artifacts.apis.io/fountain-com/skills/fountain-com-manage-workers.md
- name: fountain-com-schedule-meeting
  slug: fountain-com-schedule-meeting
  url: https://artifacts.apis.io/fountain-com/skills/fountain-com-schedule-meeting.md
slug: fountain-com
tags:
- Hiring
- Recruiting
- Applicant Tracking
- Frontline Hiring
- Hourly Workforce
- Human Resources
- Onboarding
website: https://www.fountain.com
---
