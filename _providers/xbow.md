---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.4
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 21
  human_in_the_loop: 1
  name: Xbow Agentic Access
  operation_count: 40
  slug: xbow-agentic-access
  summary_line: 40 operations · 21 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://console.xbow.com/api/v1
  baseurl_source: declared
  description: Endpoints related to assessments for assets. All endpoints require an _organization_ API key.
  name: Xbow Assessments API
  slug: xbow-assessments-api
- baseURL: https://console.xbow.com/api/v1
  baseurl_source: declared
  description: Endpoints related to assets within an organization. All endpoints require an _organization_ API key.
  name: Xbow Assets API
  slug: xbow-assets-api
- baseURL: https://console.xbow.com/api/v1
  baseurl_source: declared
  description: Endpoints for viewing and managing findings. All endpoints require an _organization_ API key.
  name: Xbow Findings API
  slug: xbow-findings-api
- baseURL: https://console.xbow.com/api/v1
  baseurl_source: declared
  description: Endpoints related to Lightspeed assessment requests.
  name: Xbow Lightspeed API
  slug: xbow-lightspeed-api
- baseURL: https://console.xbow.com/api/v1
  baseurl_source: declared
  description: Instance metadata endpoints.
  name: Xbow Meta API
  slug: xbow-meta-api
- baseURL: https://console.xbow.com/api/v1
  baseurl_source: declared
  description: Endpoints related to organizations and their management.
  name: Xbow Organizations API
  slug: xbow-organizations-api
- baseURL: https://console.xbow.com/api/v1
  baseurl_source: declared
  description: Endpoints for downloading and viewing reports. All endpoints require an _organization_ API key.
  name: Xbow Reports API
  slug: xbow-reports-api
- baseURL: https://console.xbow.com/api/v1
  baseurl_source: declared
  description: 'Upload and manage files used in assessments, such as source code archives. All endpoints require an _organization_ API key. ## Upload flow Resources use a multipart S3 upload. The full flow is: 1. **C'
  name: Xbow Resources API
  slug: xbow-resources-api
- baseURL: https://console.xbow.com/api/v1
  baseurl_source: declared
  description: Manage webhook subscriptions and receive event notifications. When creating an organization, you may provide an HTTPS webhook URL to receive events related to the organization's resources. We implemen
  name: Xbow Webhooks API
  slug: xbow-webhooks-api
artifact_total: 31
asyncapis:
- description: ''
  name: Xbow Webhooks
  slug: xbow-webhooks
collections:
- collection_type: open
  name: XBOW Assessments API
  slug: open-xbow-assessments-api
- collection_type: open
  name: XBOW Assessments Assets API
  slug: open-xbow-assets-api
- collection_type: open
  name: XBOW Assessments Findings API
  slug: open-xbow-findings-api
- collection_type: open
  name: XBOW Assessments Lightspeed API
  slug: open-xbow-lightspeed-api
- collection_type: open
  name: XBOW Assessments Meta API
  slug: open-xbow-meta-api
- collection_type: open
  name: XBOW Assessments Organizations API
  slug: open-xbow-organizations-api
- collection_type: open
  name: XBOW Assessments Reports API
  slug: open-xbow-reports-api
- collection_type: open
  name: XBOW Assessments Resources API
  slug: open-xbow-resources-api
- collection_type: open
  name: XBOW Assessments Webhooks API
  slug: open-xbow-webhooks-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/xbow/overview
- group: commercial
  href: https://artifacts.apis.io/xbow/plans/xbow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/xbow-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/xbow/capabilities/xbow-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/xbow-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/xbow/overlays/xbow-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/xbow-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/xbow/agentic-access/xbow-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/xbow-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/xbow/security/xbow-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/xbow-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/xbow/security/xbow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xbow-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/xbow/authentication/xbow-authentication.yml
  title: ''
  type: Authentication
  url: authentication/xbow-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://xbow.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.xbow.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.xbow.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.xbow.com/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.xbow.com/console/get-started/introduction/
- group: operate
  title: ''
  type: Support
  url: mailto:support@xbow.com
- group: company
  title: ''
  type: Blog
  url: https://xbow.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/xbow-engineering
- group: commercial
  title: ''
  type: Pricing
  url: https://xbow.com/pricing
- group: start
  title: ''
  type: Login
  url: https://console.xbow.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://xbow.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xbow.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.xbow.com
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.xbow.com/
- group: auth
  title: ''
  type: Compliance
  url: https://docs.xbow.com/console/get-started/trust-and-safety/
- group: auth
  title: ''
  type: Security
  url: https://xbow.com/security-policy
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.xbow.com/api/#description/version-lifecycle
- group: agent
  href: https://artifacts.apis.io/xbow/llms/xbow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xbow-llms.txt
- group: agent
  href: https://artifacts.apis.io/xbow/mcp/xbow-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/xbow-mcp.yml
- group: design
  href: https://artifacts.apis.io/xbow/asyncapi/xbow-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/xbow-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/xbow/changelog/xbow-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/xbow-changelog.yml
- group: design
  href: https://artifacts.apis.io/xbow/conventions/xbow-conventions.yml
  title: ''
  type: Conventions
  url: conventions/xbow-conventions.yml
- group: design
  href: https://artifacts.apis.io/xbow/errors/xbow-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/xbow-problem-types.yml
- group: design
  href: https://artifacts.apis.io/xbow/lifecycle/xbow-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/xbow-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/xbow/conformance/xbow-conformance.yml
  title: ''
  type: Conformance
  url: conformance/xbow-conformance.yml
- group: design
  href: https://artifacts.apis.io/xbow/data-model/xbow-data-model.yml
  title: ''
  type: DataModel
  url: data-model/xbow-data-model.yml
- group: agent
  href: https://artifacts.apis.io/xbow/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/xbow/terms/xbow-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/xbow-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/xbow/privacy/xbow-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/xbow-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/xbow/deprecation/xbow-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/xbow-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/xbow/compliance/xbow-compliance.yml
  title: ''
  type: Attestations
  url: compliance/xbow-compliance.yml
- group: other
  href: https://artifacts.apis.io/xbow/eligibility/xbow-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/xbow-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/xbow/ai-preferences/xbow-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/xbow-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/xbow/data-license/xbow-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/xbow-data-license.yml
created: '2026-07-17'
description: 'XBOW is an autonomous offensive security platform that uses AI to perform penetration testing with real exploit validation — it identifies vulnerabilities, chains them into attack paths, and proves exploitability before findings reach security teams. The XBOW API (public preview) exposes the full platform workflow: register assets, launch and manage assessments, fetch validated findings and reports, upload source-code resources for gray-box testing, and subscribe webhooks with Ed25519-signed deliveries. XBOW has ranked #1 on the HackerOne and Microsoft MSRC leaderboards and is used by 150+ security teams.'
finops:
- has_sources: true
  method: derived
  name: Xbow Finops
  primary_unit: ''
  service_category: ''
  slug: xbow-finops
  template: true
image: https://docs.xbow.com/xbow-logomark.svg
layout: provider
modified: '2026-07-21'
name: Xbow
nav: Providers
network: true
overview: 'Xbow publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Assessments API, Assets API, Findings API, and 6 more. Tagged areas include Security, Penetration Testing, Offensive Security, Artificial Intelligence, and Vulnerability Management.


  The Xbow catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Xbow''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 35 more developer resources.'
plans:
- name: Xbow Plans Pricing
  plan_count: 0
  slug: xbow-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Xbow API Rules
  rule_count: 57
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 5
  slug: xbow-rules
score:
  band: strong
  composite: 64.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.64
      facet: regulatory
      mean: 15.1
      score: 32.7
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 59.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.4
  coverage:
    artifact_dirs: 41
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 63.5
    developer_ergonomics: 60.1
    discoverability: 73.2
    operational_transparency: 66.7
  previous_composite: 64.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/xbow/xbow-2026-08-17T083001.png
security:
- kind: authentication
  name: Xbow Authentication
  slug: xbow-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Xbow Domain Security
  slug: xbow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Xbow Vulnerability Disclosure
  slug: xbow-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Xbow Trust Center
  slug: xbow-trust-center
  summary_line: SOC 2 Type 1, SOC 2 Type 2, GDPR, HIPAA
skill_count: 4
skills:
- name: Sync XBOW findings into an external ticketing workflow
  slug: xbow-findings-workflow
- name: Run an XBOW assessment and collect validated findings
  slug: xbow-run-assessment
- name: Upload source code to guide gray-box testing
  slug: xbow-upload-source-resource
- name: Subscribe to XBOW webhooks with verified signatures
  slug: xbow-webhook-subscription
slug: xbow
tags:
- Security
- Penetration Testing
- Offensive Security
- Artificial Intelligence
- Vulnerability Management
- Cybersecurity
- Application Security
website: https://xbow.com
---
