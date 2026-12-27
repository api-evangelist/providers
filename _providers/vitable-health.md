---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 32
  human_in_the_loop: 3
  name: Vitable Health Agentic Access
  operation_count: 80
  slug: vitable-health-agentic-access
  summary_line: 80 operations · 32 acting · 3 human-in-the-loop
api_count: 2
apis:
- description: Remote MCP server advertised in the Vitable developer docs llms.txt for AI clients (Claude Code, Cursor). Hosted by the Fern docs platform, it exposes documentation tools (searchDocs, keywordSearch, a
  name: Vitable Docs MCP Server
  slug: vitable-docs-mcp
- baseURL: https://api.vitablehealth.com
  baseurl_source: declared
  description: The Auth API from Vitable Health, for auth.
  name: Vitable Health Auth API
  slug: vitable-health-auth-api
- baseURL: https://api.vitablehealth.com
  baseurl_source: declared
  description: The carrierApplications API from Vitable Health, for carrierapplications.
  name: Vitable Health Carrier Applications API
  slug: vitable-health-carrierapplications-api
- baseURL: https://api.vitablehealth.com
  baseurl_source: declared
  description: The Employees API from Vitable Health, for employees.
  name: Vitable Health Employees API
  slug: vitable-health-employees-api
- baseURL: https://api.vitablehealth.com
  baseurl_source: declared
  description: The Employers API from Vitable Health, for employers.
  name: Vitable Health Employers API
  slug: vitable-health-employers-api
- baseURL: https://api.vitablehealth.com
  baseurl_source: declared
  description: The enrollments API from Vitable Health, for enrollments.
  name: Vitable Health Enrollments API
  slug: vitable-health-enrollments-api
- baseURL: https://api.vitablehealth.com
  baseurl_source: declared
  description: The Groups API from Vitable Health, for groups.
  name: Vitable Health Groups API
  slug: vitable-health-groups-api
- baseURL: https://api.vitablehealth.com
  baseurl_source: declared
  description: The healthWallets API from Vitable Health, for healthwallets.
  name: Vitable Health Health Wallets API
  slug: vitable-health-healthwallets-api
- baseURL: https://api.vitablehealth.com
  baseurl_source: declared
  description: The Members API from Vitable Health, for members.
  name: Vitable Health Members API
  slug: vitable-health-members-api
- baseURL: https://api.vitablehealth.com
  baseurl_source: declared
  description: The organizationDomains API from Vitable Health, for organizationdomains.
  name: Vitable Health Organization Domains API
  slug: vitable-health-organizationdomains-api
- baseURL: https://api.vitablehealth.com
  baseurl_source: declared
  description: The Organizations API from Vitable Health, for organizations.
  name: Vitable Health Organizations API
  slug: vitable-health-organizations-api
- baseURL: https://api.vitablehealth.com
  baseurl_source: declared
  description: The organizationUserInvitations API from Vitable Health, for organizationuserinvitations.
  name: Vitable Health Organization User Invitations API
  slug: vitable-health-organizationuserinvitations-api
- baseURL: https://api.vitablehealth.com
  baseurl_source: declared
  description: The Plans API from Vitable Health, for plans.
  name: Vitable Health Plans API
  slug: vitable-health-plans-api
- baseURL: https://api.vitablehealth.com
  baseurl_source: declared
  description: The sync API from Vitable Health, for sync.
  name: Vitable Health Sync API
  slug: vitable-health-sync-api
- baseURL: https://api.vitablehealth.com
  baseurl_source: declared
  description: The webhookEvents API from Vitable Health, for webhookevents.
  name: Vitable Health Webhook Events API
  slug: vitable-health-webhookevents-api
artifact_total: 36
asyncapis:
- description: ''
  name: Vitable Health Webhooks Catalog
  slug: vitable-health-webhooks-catalog
- description: ''
  name: Vitable Health Webhooks
  slug: vitable-health-webhooks
common:
- group: design
  href: https://artifacts.apis.io/vitable-health/asyncapi/vitable-health-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/vitable-health-webhooks.yml
- group: design
  href: https://artifacts.apis.io/vitable-health/lifecycle/vitable-health-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vitable-health-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/vitable-health/agentic-access/vitable-health-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vitable-health-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/vitable-health/rules/vitable-health-rules.yml
  title: ''
  type: Spectral
  url: rules/vitable-health-rules.yml
- group: design
  href: https://artifacts.apis.io/vitable-health/json-ld/vitable-health-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vitable-health-context.jsonld
- group: design
  href: https://artifacts.apis.io/vitable-health/vocabulary/vitable-health-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vitable-health-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vitable-health/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vitable-health/asyncapi/vitable-health-webhooks-catalog.yml
  title: ''
  type: Webhooks
  url: asyncapi/vitable-health-webhooks-catalog.yml
- group: design
  href: https://artifacts.apis.io/vitable-health/data-model/vitable-health-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vitable-health-data-model.yml
- group: design
  href: https://artifacts.apis.io/vitable-health/components/vitable-health-components.yml
  title: ''
  type: Components
  url: components/vitable-health-components.yml
- group: design
  href: https://artifacts.apis.io/vitable-health/conventions/vitable-health-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vitable-health-conventions.yml
- group: start
  href: https://artifacts.apis.io/vitable-health/sandbox/vitable-health-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/vitable-health-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.vitablehealth.com/security
- group: design
  href: https://artifacts.apis.io/vitable-health/errors/vitable-health-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vitable-health-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vitable-health/conformance/vitable-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vitable-health-conformance.yml
- group: other
  href: https://artifacts.apis.io/vitable-health/overlays/vitable-health-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/vitable-health-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/vitable-health/llms/vitable-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vitable-health-llms.txt
- group: build
  href: https://artifacts.apis.io/vitable-health/mcp/vitable-health-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/vitable-health-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/vitable-health/mcp/vitable-health-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vitable-health-mcp.yml
- group: auth
  href: https://artifacts.apis.io/vitable-health/well-known/vitable-health-developer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vitable-health-developer-security.txt
- group: agent
  href: https://artifacts.apis.io/vitable-health/well-known/vitable-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vitable-health-well-known.yml
- group: other
  href: https://artifacts.apis.io/vitable-health/hosts/vitable-health-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vitable-health-hosts.yml
- group: build
  href: https://artifacts.apis.io/vitable-health/integrations/vitable-health-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/vitable-health-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/vitable-health/vendors/vitable-health-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vitable-health-vendors.yml
- group: build
  href: https://artifacts.apis.io/vitable-health/packages/vitable-health-packages.yml
  title: ''
  type: SDKs
  url: packages/vitable-health-packages.yml
- group: build
  href: https://artifacts.apis.io/vitable-health/packages/vitable-health-packages.yml
  title: ''
  type: Packages
  url: packages/vitable-health-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.vitablehealth.com/
- group: auth
  title: ''
  type: Security
  url: https://www.vitablehealth.com/security
- group: auth
  href: https://artifacts.apis.io/vitable-health/authentication/vitable-health-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vitable-health-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vitable-health/security/vitable-health-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vitable-health-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/vitable-health/security/vitable-health-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vitable-health-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vitable-health/security/vitable-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vitable-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vitablehealth.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.vitablehealth.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.vitablehealth.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.vitablehealth.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.vitablehealth.com/embedded_benefits/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.vitablehealth.com/blogs
- group: company
  title: ''
  type: Newsroom
  url: https://www.vitablehealth.com/news
- group: start
  title: ''
  type: Login
  url: https://app.vitablehealth.com/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vitablehealth.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vitablehealth.com/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Vitable-Inc
- group: design
  title: ''
  type: Webhooks
  url: https://developer.vitablehealth.com/webhooks
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.vitablehealth.com/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://www.vitablehealth.com/privacy
created: '2026-12-24'
description: 'Vitable Health (Vitable Inc., Philadelphia, Y Combinator) is a health benefits platform for hourly and frontline workforces, pairing $0 virtual primary care with ACA-compliant coverage (MEC, ICHRA, QSEHRA), managed ACA compliance and benefits administration. Its Vitable Connect API lets HR, payroll and workforce platforms embed benefits: onboard employers and groups, sync employee census and members, run enrollments and carrier applications, read invoices and payroll deductions, and receive webhook events, with SDKs for TypeScript, Python, Ruby and Java and embeddable Vitable Drops widgets.'
image: https://cdn.prod.website-files.com/6875fdab8fc06f03ff749245/689b9bc490d2eaa0ad25d4e8_Image%20for%20Webpages.png
json_schemas:
- name: CreateEmployeeRequest
  property_count: 13
  slug: vitable-health-create-employee-request
- name: CreateMemberDependentRequest
  property_count: 10
  slug: vitable-health-create-member-dependent-request
- name: CreateMemberQualifyingLifeEventRequest
  property_count: 2
  slug: vitable-health-create-member-qualifying-life-event-request
- name: PatchedUpdateEmployeeRequest
  property_count: 8
  slug: vitable-health-patched-update-employee-request
- name: RecordCarrierApplicationStatusUpdateRequest
  property_count: 10
  slug: vitable-health-record-carrier-application-status-update-request
- name: SubmitPayrollAccessSetupRequest
  property_count: 23
  slug: vitable-health-submit-payroll-access-setup-request
jsonld:
- class_count: 120
  name: Vitable Health Context
  property_count: 201
  slug: vitable-health-context
layout: provider
mcp_servers:
- description: Remote MCP server advertised in the Vitable developer docs ("For AI client integration (Claude Code, Cursor, etc.), connect to the MCP server at https://developer.vitablehealth.com/_mcp/server"). serv
  name: Vitable Docs MCP Server
  slug: vitable-docs-mcp-server
modified: '2026-12-24'
name: Vitable Health
nav: Providers
network: true
overview: 'Vitable Health publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Auth API, Carrier Applications API, Employees API, and 12 more. Tagged areas include Company, Health Benefits, Healthcare, Embedded Benefits, and ICHRA.


  The Vitable Health catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Vitable Health''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, and 40 more developer resources.'
plans:
- name: Vitable Health Plans Pricing
  plan_count: 0
  slug: vitable-health-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Vitable Health Rate Limits
  slug: vitable-health-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Vitable Health API Rules
  rule_count: 54
  severity_counts:
    error: 46
    hint: 0
    info: 2
    warn: 6
  slug: vitable-health-rules
score:
  band: strong
  composite: 63.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.51
      facet: regulatory
      mean: 12.1
      score: 35.5
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 57.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.91
  coverage:
    artifact_dirs: 29
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 79.2
    developer_ergonomics: 66.9
    discoverability: 86.7
    operational_transparency: 35.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 14
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 35.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Vitable Health Authentication
  slug: vitable-health-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Vitable Health Domain Security
  slug: vitable-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Vitable Health Vulnerability Disclosure
  slug: vitable-health-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Vitable Health Trust Center
  slug: vitable-health-trust-center
  summary_line: SOC 2, HIPAA
skill_count: 3
skills:
- name: vitable-health-embed-drops
  slug: vitable-health-embed-drops
  url: https://artifacts.apis.io/vitable-health/skills/vitable-health-embed-drops.md
- name: vitable-health-enroll-employee
  slug: vitable-health-enroll-employee
  url: https://artifacts.apis.io/vitable-health/skills/vitable-health-enroll-employee.md
- name: vitable-health-onboard-employer
  slug: vitable-health-onboard-employer
  url: https://artifacts.apis.io/vitable-health/skills/vitable-health-onboard-employer.md
slug: vitable-health
tags:
- Company
- Health Benefits
- Healthcare
- Embedded Benefits
- ICHRA
- Payroll
- Human Resources
- Insurance
- Webhook
website: https://www.vitablehealth.com/
---
