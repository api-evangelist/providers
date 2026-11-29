---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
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
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.4
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 55
  human_in_the_loop: 2
  name: Unqork Agentic Access
  operation_count: 94
  slug: unqork-agentic-access
  summary_line: 94 operations · 55 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://training.unqork.io/api/1.0
  baseurl_source: declared
  description: 'An application is the parent of a group of one or more elements. An application can be of either ''Module'' (type is `form` in DB) or ''Workflow'' type. ''Module'' type application cannot have workflow but '
  name: Unqork Applications API
  slug: unqork-applications-api
- baseURL: https://training.unqork.io/api/1.0
  baseurl_source: declared
  description: The Authentication API from Unqork — 1 operation(s) for authentication.
  name: Unqork Authentication API
  slug: unqork-authentication-api
- baseURL: https://training.unqork.io/api/1.0
  baseurl_source: declared
  description: The Credentials API from Unqork — 3 operation(s) for credentials.
  name: Unqork Credentials API
  slug: unqork-credentials-api
- baseURL: https://training.unqork.io/api/1.0
  baseurl_source: declared
  description: The Data Collections API from Unqork — 2 operation(s) for data collections.
  name: Unqork Data Collections API
  slug: unqork-data-collections-api
- baseURL: https://training.unqork.io/api/1.0
  baseurl_source: declared
  description: The Data Model Records API from Unqork — 1 operation(s) for data model records.
  name: Unqork Data Model Records API
  slug: unqork-data-model-records-api
- baseURL: https://training.unqork.io/api/1.0
  baseurl_source: declared
  description: The Global Variables API from Unqork — 2 operation(s) for global variables.
  name: Unqork Global Variables API
  slug: unqork-global-variables-api
- baseURL: https://training.unqork.io/api/1.0
  baseurl_source: declared
  description: The following endpoints are available to "Administrator" users only.
  name: Unqork Groups API
  slug: unqork-groups-api
- baseURL: https://training.unqork.io/api/1.0
  baseurl_source: declared
  description: The Logs API from Unqork — 1 operation(s) for logs.
  name: Unqork Logs API
  slug: unqork-logs-api
- baseURL: https://training.unqork.io/api/1.0
  baseurl_source: declared
  description: The Modules API from Unqork — 5 operation(s) for modules.
  name: Unqork Modules API
  slug: unqork-modules-api
- baseURL: https://training.unqork.io/api/1.0
  baseurl_source: declared
  description: The following endpoints are available to "Administrator" users and users with the "Promote" permission for the resource.
  name: Unqork Promotions API
  slug: unqork-promotions-api
- baseURL: https://training.unqork.io/api/1.0
  baseurl_source: declared
  description: The Query API from Unqork — 1 operation(s) for query.
  name: Unqork Query API
  slug: unqork-query-api
- baseURL: https://training.unqork.io/api/1.0
  baseurl_source: declared
  description: The Revisions API from Unqork — 4 operation(s) for revisions.
  name: Unqork Revisions API
  slug: unqork-revisions-api
- baseURL: https://training.unqork.io/api/1.0
  baseurl_source: declared
  description: The Search Configs API from Unqork — 1 operation(s) for search configs.
  name: Unqork Search Configs API
  slug: unqork-search-configs-api
- baseURL: https://training.unqork.io/api/1.0
  baseurl_source: declared
  description: The Submissions API from Unqork — 8 operation(s) for submissions.
  name: Unqork Submissions API
  slug: unqork-submissions-api
- baseURL: https://training.unqork.io/api/1.0
  baseurl_source: declared
  description: 'The following endpoints are available to "Administrator" users only. Transforms should expect the following input data structure: ***NJK (in):***<br/> Input includes only the `data.rawData` part of th'
  name: Unqork Transforms API
  slug: unqork-transforms-api
- baseURL: https://training.unqork.io/api/1.0
  baseurl_source: declared
  description: The following endpoints are available to "Administrator" users only.
  name: Unqork Users API
  slug: unqork-users-api
- baseURL: https://training.unqork.io/api/1.0
  baseurl_source: declared
  description: The Workflow API from Unqork — 10 operation(s) for workflow.
  name: Unqork Workflow API
  slug: unqork-workflow-api
artifact_total: 34
asyncapis:
- description: ''
  name: Unqork Webhooks
  slug: unqork-webhooks
collections:
- collection_type: open
  name: Unqork Customer API
  slug: open-unqork-customer-api
common:
- group: operate
  href: https://artifacts.apis.io/unqork/rate-limits/unqork-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/unqork-rate-limits.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://unqork.com/resource-center/feed/
- group: commercial
  href: https://artifacts.apis.io/unqork/plans/unqork-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unqork-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/unqork/capabilities/unqork-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/unqork-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/unqork/overlays/unqork-customer-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/unqork-customer-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/unqork/mcp/unqork-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/unqork-mcp.yml
- group: agent
  href: https://artifacts.apis.io/unqork/agentic-access/unqork-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/unqork-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/unqork/security/unqork-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unqork-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://unqork.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.unqork.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.unqork.io/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.unqork.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.unqork.io/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://community.unqork.com/
- group: company
  title: ''
  type: Blog
  url: https://unqork.com/resource-center/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/unqork-external
- group: start
  title: ''
  type: SignUp
  url: https://community.unqork.com/member/register
- group: commercial
  title: ''
  type: Pricing
  url: https://unqork.com/pricing-meeting-request/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://unqork.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://unqork.com/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.unqork.com/
- group: auth
  title: ''
  type: Security
  url: https://unqork.com/security/
- group: auth
  title: ''
  type: Compliance
  url: https://unqork.com/security-compliance/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.unqork.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.unqork.io/docs/unqork-release-notes
- group: learn
  title: ''
  type: Training
  url: https://academy.unqork.com/
- group: agent
  href: https://artifacts.apis.io/unqork/llms/unqork-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unqork-llms.txt
- group: auth
  href: https://artifacts.apis.io/unqork/security/unqork-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/unqork-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/unqork/lifecycle/unqork-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/unqork-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/unqork/changelog/unqork-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/unqork-changelog.yml
- group: design
  href: https://artifacts.apis.io/unqork/conformance/unqork-conformance.yml
  title: ''
  type: Conformance
  url: conformance/unqork-conformance.yml
- group: build
  href: https://artifacts.apis.io/unqork/packages/unqork-packages.yml
  title: ''
  type: Packages
  url: packages/unqork-packages.yml
- group: start
  href: https://artifacts.apis.io/unqork/sandbox/unqork-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/unqork-sandbox.yml
- group: design
  href: https://artifacts.apis.io/unqork/components/unqork-components.yml
  title: ''
  type: Components
  url: components/unqork-components.yml
- group: design
  href: https://artifacts.apis.io/unqork/asyncapi/unqork-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/unqork-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/unqork/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/unqork/terms/unqork-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/unqork-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/unqork/privacy/unqork-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/unqork-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/unqork/compliance/unqork-compliance.yml
  title: ''
  type: Attestations
  url: compliance/unqork-compliance.yml
- group: other
  href: https://artifacts.apis.io/unqork/eligibility/unqork-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/unqork-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/unqork/ai-preferences/unqork-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/unqork-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/unqork/data-license/unqork-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/unqork-data-license.yml
created: '2026-07-31'
description: Unqork is an enterprise application development platform — a no-code / "codeless" platform-as-a-service used by banks, insurers, healthcare organizations and government agencies to build and operate complex, regulated business applications without hand-written application code. Creators assemble applications from modules, workflows, components and data models in the Unqork Designer, and the platform exposes a REST Customer API (documented as OpenAPI 3.0.3 at developers.unqork.io) that lets external systems manage submissions, modules, applications, workflows, users, groups, promotions, transforms, global variables and API access credentials in an Unqork environment. The API is served per-tenant at https://{subdomain}.unqork.io/api/1.0, secured with OAuth 2.0 client-credentials and password grants issued through API Access Management, and the platform ships on a quarterly GA release cadence with weekly patch releases.
finops:
- has_sources: true
  method: derived
  name: Unqork Finops
  primary_unit: ''
  service_category: ''
  slug: unqork-finops
  template: true
image: https://developers.unqork.io/unqork-logo.png
layout: provider
modified: '2026-10-06'
name: Unqork
nav: Providers
network: true
overview: 'Unqork publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Applications API, Authentication API, Credentials API, and 14 more. Tagged areas include Company, No-Code, Low-Code, Application Development, and Enterprise Software.


  The Unqork catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Unqork''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, pricing, and 35 more developer resources.'
plans:
- name: Unqork Plans Pricing
  plan_count: 0
  slug: unqork-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 2
  name: Unqork Rate Limits
  slug: unqork-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Unqork API Rules
  rule_count: 57
  severity_counts:
    error: 47
    hint: 0
    info: 3
    warn: 7
  slug: unqork-rules
scopes:
- name: Unqork Scopes
  scope_count: 1
  slug: unqork-scopes
  summary_line: 1 scope · clientCredentials/password
score:
  band: strong
  composite: 64.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.48
      facet: regulatory
      mean: 16.6
      score: 46.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.73
  coverage:
    artifact_dirs: 43
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 31.8
    contract_quality: 56.0
    developer_ergonomics: 66.1
    discoverability: 73.2
    operational_transparency: 69.0
  previous_composite: 64.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 17
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 46.5
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/unqork/unqork-2026-08-17T082627.png
security:
- kind: authentication
  name: Unqork Authentication
  slug: unqork-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Unqork Domain Security
  slug: unqork-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Unqork Vulnerability Disclosure
  slug: unqork-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Unqork Trust Center
  slug: unqork-trust-center
  summary_line: SOC 2 Type II, ISO/IEC 27001:2013, HIPAA, FedRAMP, GDPR
skill_count: 5
skills:
- name: Authenticate to Unqork and read submission data
  slug: unqork-authenticate-and-read-submissions
- name: Create, execute and correct an Unqork submission
  slug: unqork-create-and-execute-submission
- name: Start, resume and schedule an Unqork workflow
  slug: unqork-drive-a-workflow
- name: Manage Unqork API credentials, users and access
  slug: unqork-manage-api-credentials-and-access
- name: Promote Unqork configuration across environments
  slug: unqork-promote-across-environments
slug: unqork
tags:
- Company
- No-Code
- Low-Code
- Application Development
- Enterprise Software
- Platform-as-a-Service
- Workflows
- Financial Services
- Insurance
- Government
- Application Modernization
website: https://unqork.com/
---
