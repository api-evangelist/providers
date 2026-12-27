---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: accessiBe Agentic Access
  operation_count: 7
  slug: accessibe-agentic-access
  summary_line: 7 operations · 4 acting
api_count: 1
apis:
- description: The accessFlow Model Context Protocol server connects AI clients such as GitHub Copilot and Cursor directly to accessFlow accessibility data. It exposes three tools — getMostUrgentIssues, getIssueReme
  name: accessFlow MCP Server
  slug: accessflow-mcp
- baseURL: https://dashboard.accessibe.com/api/v1/partners
  baseurl_source: declared
  description: The Accounts API from accessiBe — 5 operation(s) for accounts.
  name: accessiBe Accounts API
  phrasing_intents:
  - id: getAccountsByAccountIdAccessWidgetLicensesByLicenseId
    intent: Get an accessWidget license
    question: What are the details of one accessWidget license for my account?
  - id: patchAccountsByAccountIdAccessWidgetLicensesByLicenseId
    intent: Update an accessWidget license
    question: How do I change the plan or contact on an existing license?
  - id: getAccountsByAccountIdAccessWidgetLicenses
    intent: List accessWidget licenses
    question: Which accessWidget licenses does my account have?
  - id: postAccountsByAccountIdAccessWidgetLicenses
    intent: Create an accessWidget license
    question: How do I add a new accessWidget license for a customer?
  - id: postAccountsByAccountIdAccessWidgetLicensesBatchCreate
    intent: Create many accessWidget licenses at once
    question: Can I create up to 150 licenses in one request?
  - id: postAccountsByAccountIdAccessWidgetLicensesBatchUpdate
    intent: Update many accessWidget licenses at once
    question: Can I update several existing licenses in a single request?
  - id: getAccountsByAccountIdAccessWidgetLicensesBatchByBatchId
    intent: Check a batch license create or update
    question: Did my batch license create succeed?
  phrasing_ops: 7
  slug: accessibe-accounts-api
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/accessibe/plans/accessibe-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/accessibe-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/accessibe/capabilities/accessibe-capability-edges.yml
  title: accessiBe Business Capability Map
  type: CapabilityMap
  url: capabilities/accessibe-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/accessibe/agentic-access/accessibe-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/accessibe-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/accessibe/security/accessibe-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/accessibe-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/accessibe/security/accessibe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/accessibe-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://accessibe.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dashboard.accessibe.com/api/v1/partners/docs
- group: docs
  title: ''
  type: Documentation
  url: https://accessibe.com/support
- group: docs
  title: ''
  type: APIReference
  url: https://dashboard.accessibe.com/api/v1/partners/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://accessibe.com/accessflow-integrate
- group: operate
  title: ''
  type: Support
  url: https://accessibe.com/support
- group: company
  title: ''
  type: Blog
  url: https://accessibe.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://accessibe.com/pricing/accesswidget
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.accessibe.com/app/signup
- group: start
  title: ''
  type: Login
  url: https://dashboard.accessibe.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://accessibe.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://accessibe.com/privacy-notice
- group: operate
  title: ''
  type: StatusPage
  url: https://status.accessibe.com
- group: auth
  title: ''
  type: Compliance
  url: https://accessibe.com/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://support.accessibe.com/hc/en-us/categories/15274937179922-Release-Notes
- group: operate
  href: https://artifacts.apis.io/accessibe/changelog/accessibe-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/accessibe-changelog.yml
- group: agent
  href: https://artifacts.apis.io/accessibe/llms/accessibe-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/accessibe-llms.txt
- group: build
  href: https://artifacts.apis.io/accessibe/packages/accessibe-packages.yml
  title: ''
  type: Packages
  url: packages/accessibe-packages.yml
- group: build
  href: https://artifacts.apis.io/accessibe/packages/accessibe-packages.yml
  title: ''
  type: SDKs
  url: packages/accessibe-packages.yml
- group: agent
  href: https://artifacts.apis.io/accessibe/mcp/accessibe-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/accessibe-mcp.yml
- group: build
  href: https://artifacts.apis.io/accessibe/mcp/accessibe-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/accessibe-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/accessibe/authentication/accessibe-authentication.yml
  title: ''
  type: Authentication
  url: authentication/accessibe-authentication.yml
- group: design
  href: https://artifacts.apis.io/accessibe/conventions/accessibe-conventions.yml
  title: ''
  type: Conventions
  url: conventions/accessibe-conventions.yml
- group: design
  href: https://artifacts.apis.io/accessibe/conventions/accessibe-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/accessibe-conventions.yml
- group: design
  href: https://artifacts.apis.io/accessibe/errors/accessibe-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/accessibe-problem-types.yml
- group: design
  href: https://artifacts.apis.io/accessibe/lifecycle/accessibe-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/accessibe-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/accessibe/conformance/accessibe-conformance.yml
  title: ''
  type: Conformance
  url: conformance/accessibe-conformance.yml
- group: design
  href: https://artifacts.apis.io/accessibe/data-model/accessibe-data-model.yml
  title: ''
  type: DataModel
  url: data-model/accessibe-data-model.yml
- group: design
  href: https://artifacts.apis.io/accessibe/components/accessibe-components.yml
  title: ''
  type: Components
  url: components/accessibe-components.yml
- group: agent
  href: https://artifacts.apis.io/accessibe/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/accessibe/overlays/accessibe-partners-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/accessibe-partners-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/accessibe/terms/accessibe-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/accessibe-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/accessibe/privacy/accessibe-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/accessibe-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/accessibe/compliance/accessibe-compliance.yml
  title: ''
  type: Attestations
  url: compliance/accessibe-compliance.yml
- group: other
  href: https://artifacts.apis.io/accessibe/eligibility/accessibe-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/accessibe-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/accessibe/ai-preferences/accessibe-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/accessibe-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/accessibe/data-license/accessibe-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/accessibe-data-license.yml
created: '2026-07-31'
description: accessiBe is a web accessibility technology company whose products help organizations make websites and web applications usable by people with disabilities and compliant with WCAG, the ADA, Section 508, AODA and the European Accessibility Act. Its portfolio spans accessWidget (an AI-driven remediation layer and end-user accessibility interface installed via an embed script), accessScan (a free single-URL compliance checker), accessFlow (a developer-first accessibility testing and monitoring platform with an SDK for Playwright, Cypress and Selenium plus CI/CD integrations), and accessServices (expert audits, user testing by people with disabilities, file and PDF remediation, and VPAT authoring). Developer surfaces include a documented Partners API for programmatic accessWidget license management and a first-party accessFlow MCP server that connects IDE AI assistants to accessibility audit findings and remediation guidance.
finops:
- has_sources: true
  method: derived
  name: accessiBe Finops
  primary_unit: website
  service_category: ''
  slug: accessibe-finops
  template: false
image: https://accessibe.com/wp-content/uploads/2026/01/favicon.png
layout: provider
mcp_servers:
- description: Remote MCP server at flow-mcp.accessibe.com; 3 tools listed.
  name: accessiBe MCP Server
  slug: flow-mcp
modified: '2026-07-31'
name: accessiBe
nav: Providers
network: true
overview: 'accessiBe publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Accounts API, and 1 more. Tagged areas include Company, Accessibility, Web Accessibility, WCAG, and ADA Compliance.


  The accessiBe catalog on APIs.io includes 1 Spectral governance ruleset.


  accessiBe''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 35 more developer resources.'
plans:
- name: accessiBe Plans Pricing
  plan_count: 7
  slug: accessibe-plans-pricing
- name: accessiBe Price Estimates
  plan_count: 0
  slug: accessibe-price-estimates
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: accessiBe API Rules
  rule_count: 66
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 2
  slug: accessibe-rules
score:
  band: strong
  composite: 56.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.63
  coverage:
    artifact_dirs: 38
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 18.2
    contract_quality: 62.2
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 26.2
  previous_composite: 56.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/accessibe/accessibe-2026-08-07T160757.png
security:
- kind: authentication
  name: accessiBe Authentication
  slug: accessibe-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: accessiBe Domain Security
  slug: accessibe-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: trust-center
  name: accessiBe Trust Center
  slug: accessibe-trust-center
  summary_line: SOC 2, GDPR
skill_count: 3
skills:
- name: Triage and remediate accessibility issues with the accessFlow MCP server
  slug: accessibe-accessflow-remediation
  url: https://artifacts.apis.io/accessibe/skills/accessibe-accessflow-remediation.md
- name: Bulk-create or bulk-update accessWidget licenses safely
  slug: accessibe-bulk-license-batch
  url: https://artifacts.apis.io/accessibe/skills/accessibe-bulk-license-batch.md
- name: Provision an accessWidget license for a domain
  slug: accessibe-provision-accesswidget-license
  url: https://artifacts.apis.io/accessibe/skills/accessibe-provision-accesswidget-license.md
slug: accessibe
tags:
- Company
- Accessibility
- Web Accessibility
- WCAG
- ADA Compliance
- Compliance
- Developer Tools
- Testing
- Quality Assurance
- Artificial Intelligence
website: https://accessibe.com
---
