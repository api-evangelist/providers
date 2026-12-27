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
  band: agent-aware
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
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Nerdio Agentic Access
  operation_count: 9
  slug: nerdio-agentic-access
  summary_line: 9 operations · 4 acting
api_count: 1
apis:
- description: REST API for Nerdio Manager for Enterprise. The API is disabled by default and is enabled per install from System > Settings > Integrations, which provisions an Entra ID application under the nerdio-n
  name: Nerdio Manager for Enterprise REST API
  slug: nerdio-manager-for-enterprise-rest-api
- description: REST API for Nerdio Manager for MSP, used by MSPs to automate at the partner and account level what they would otherwise do in the NMM console — creating and managing host pools, session hosts and des
  name: Nerdio Manager for MSP Partner API
  slug: nerdio-manager-for-msp-partner-api
- baseURL: https://nmm-distributor-api.nerdio.net
  baseurl_source: declared
  description: The Health API from Nerdio — 1 operation(s) for health.
  name: Nerdio Health API
  phrasing_intents:
  - id: getApiV{version}Checkhealth
    intent: Check the health of the API
    question: Is the NMM Distributor API up and responding?
  phrasing_ops: 1
  slug: nerdio-health-api
- baseURL: https://nmm-distributor-api.nerdio.net
  baseurl_source: declared
  description: The Install API from Nerdio — 5 operation(s) for install.
  name: Nerdio Install API
  phrasing_intents:
  - id: getApiV{version}Installs
    intent: List my registered NMM installs
    question: Which NMM installs have I registered through the API or Mothership?
  - id: postApiV{version}Register
    intent: Claim an MSP partner's NMM installs
    question: Can my distributor claim an existing partner's NMM installs in Azure?
  - id: putApiV{version}Suspend
    intent: Suspend all NMM installs in a subscription
    question: Can I suspend every NMM install in an Azure subscription at once?
  - id: putApiV{version}Reactivate
    intent: Reactivate suspended NMM installs
    question: Can I unsuspend all my suspended NMM installs?
  - id: deleteApiV{version}Cancel
    intent: Unregister and suspend partner NMM installs
    question: Can my distributor unregister a partner's NMM installs and suspend them?
  phrasing_ops: 5
  slug: nerdio-install-api
- baseURL: https://nmm-distributor-api.nerdio.net
  baseurl_source: declared
  description: The Invoices API from Nerdio — 2 operation(s) for invoices.
  name: Nerdio Invoices API
  phrasing_intents:
  - id: getApiV{version}Invoices
    intent: Collect monthly consumption for billing
    question: How do I pull usage data for a month to bill partners?
  - id: getApiV{version}InvoicesGrouped
    intent: Group consumption by partner and account
    question: Can I see each partner's usage totals grouped by account?
  phrasing_ops: 2
  slug: nerdio-invoices-api
- baseURL: https://nmm-distributor-api.nerdio.net
  baseurl_source: declared
  description: The Usage API from Nerdio — 1 operation(s) for usage.
  name: Nerdio Usage API
  phrasing_intents:
  - id: getApiV{version}Usage
    intent: Collect usage information
    question: How many NMM installs were used in a given period?
  phrasing_ops: 1
  slug: nerdio-usage-api
artifact_total: 16
asyncapis:
- description: ''
  name: Nerdio Notifications Webhooks
  slug: nerdio-notifications-webhooks
collections:
- collection_type: open
  name: NMM Distributor API
  slug: open-nerdio-distributor-api
common:
- group: company
  title: ''
  type: Blog
  url: https://getnerdio.com/resources/?types[]=blog
- group: company
  title: ''
  type: BlogRSS
  url: https://getnerdio.com/resources/feed/
- group: other
  href: https://artifacts.apis.io/nerdio/capabilities/nerdio-capability-edges.yml
  title: Nerdio Business Capability Map
  type: CapabilityMap
  url: capabilities/nerdio-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/nerdio/overlays/nerdio-distributor-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nerdio-distributor-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/nerdio/mcp/nerdio-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/nerdio-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nerdio/agentic-access/nerdio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nerdio-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nerdio/security/nerdio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nerdio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getnerdio.com/
- group: docs
  title: ''
  type: Documentation
  url: https://nmehelp.getnerdio.com/hc/en-us
- group: docs
  title: ''
  type: APIReference
  url: https://nmm-distributor-api.nerdio.net/swagger/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://nmehelp.getnerdio.com/hc/en-us/articles/26124297445901-Getting-Started-with-REST-API-Integration
- group: operate
  title: ''
  type: Support
  url: https://getnerdio.com/support/
- group: company
  title: ''
  type: Blog
  url: https://getnerdio.com/resources/?types%5B%5D=blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Get-Nerdio
- group: operate
  title: ''
  type: Roadmap
  url: https://nmeroadmap.getnerdio.com
- group: commercial
  title: ''
  type: Pricing
  url: https://getnerdio.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://getnerdio.com/nerdio-manager-free-trial/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getnerdio.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getnerdio.com/privacy-policy/
- group: auth
  title: ''
  type: TrustCenter
  url: https://getnerdio.com/nerdio-trust-center/
- group: auth
  title: ''
  type: Compliance
  url: https://getnerdio.com/nerdio-trust-center/
- group: operate
  href: https://artifacts.apis.io/nerdio/changelog/nerdio-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nerdio-changelog.yml
- group: design
  href: https://artifacts.apis.io/nerdio/lifecycle/nerdio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nerdio-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://nmehelp.getnerdio.com/hc/en-us/articles/29088961923981-REST-API-Deprecated-Endpoints-and-Properties
- group: auth
  href: https://artifacts.apis.io/nerdio/authentication/nerdio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nerdio-authentication.yml
- group: design
  href: https://artifacts.apis.io/nerdio/conventions/nerdio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nerdio-conventions.yml
- group: design
  href: https://artifacts.apis.io/nerdio/conformance/nerdio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nerdio-conformance.yml
- group: design
  href: https://artifacts.apis.io/nerdio/errors/nerdio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nerdio-problem-types.yml
- group: build
  href: https://artifacts.apis.io/nerdio/packages/nerdio-packages.yml
  title: ''
  type: Packages
  url: packages/nerdio-packages.yml
- group: build
  href: https://artifacts.apis.io/nerdio/packages/nerdio-packages.yml
  title: ''
  type: SDKs
  url: packages/nerdio-packages.yml
- group: build
  href: https://artifacts.apis.io/nerdio/cli/nerdio-cli.yml
  title: ''
  type: CLI
  url: cli/nerdio-cli.yml
- group: design
  href: https://artifacts.apis.io/nerdio/data-model/nerdio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nerdio-data-model.yml
- group: design
  href: https://artifacts.apis.io/nerdio/asyncapi/nerdio-notifications-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/nerdio-notifications-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/nerdio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/nerdio/llms/nerdio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nerdio-llms.txt
- group: other
  href: https://artifacts.apis.io/nerdio/privacy/nerdio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nerdio-privacy-policy.yml
created: '2026-08-01'
description: Nerdio (Nerdio, Inc., founded 2017, Chicago) builds automation and cost-optimization software for Microsoft cloud desktop environments — Azure Virtual Desktop, Windows 365, Intune and Microsoft 365. Its two products are Nerdio Manager for Enterprise (NME), an Azure-hosted management layer that IT departments deploy into their own Azure subscription to provision AVD host pools, manage desktop images, run scripted actions and drive auto-scale, and Nerdio Manager for MSP (NMM), a multi-tenant console managed service providers use to run hundreds of client environments. Both products expose a REST API that customers enable per install (OAuth2 client-credentials against Microsoft Entra ID, with Swagger and a downloadable Postman collection served from the install itself), and Nerdio additionally operates a public, internet-facing Distributor API used by NMM distributors to register, suspend, reactivate and cancel partner installs and to pull usage and invoice data. Nerdio publishes
  a first-party PowerShell module generated from the NME API specification with AutoRest.
image: https://getnerdio.com/wp-content/themes/nrd/assets/images/logo.svg
layout: provider
modified: '2026-10-06'
name: Nerdio
nav: Providers
network: true
overview: 'Nerdio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Health API, Install API, Invoices API, and 3 more. Tagged areas include Company, Azure Virtual Desktop, Windows 365, Virtual Desktop Infrastructure, and Cloud Desktop Management.


  The Nerdio catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Nerdio''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, pricing, signup flow, and 29 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: Nerdio API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: nerdio-rules
score:
  band: developing
  composite: 50.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.49
  coverage:
    artifact_dirs: 32
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 49.7
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 33.3
  previous_composite: 50.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nerdio/nerdio-2026-08-07T184907.png
security:
- kind: authentication
  name: Nerdio Authentication
  slug: nerdio-authentication
  summary_line: apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: Nerdio Domain Security
  slug: nerdio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Nerdio Vulnerability Disclosure
  slug: nerdio-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Nerdio Trust Center
  slug: nerdio-trust-center
  summary_line: SOC 2, GDPR
skill_count: 2
skills:
- name: Collect Nerdio Manager usage and invoice data for billing
  slug: nerdio-collect-usage-and-invoices
  url: https://artifacts.apis.io/nerdio/skills/nerdio-collect-usage-and-invoices.md
- name: Register and manage a partner's Nerdio Manager installs
  slug: nerdio-register-partner-install
  url: https://artifacts.apis.io/nerdio/skills/nerdio-register-partner-install.md
slug: nerdio
tags:
- Company
- Azure Virtual Desktop
- Windows 365
- Virtual Desktop Infrastructure
- Cloud Desktop Management
- Microsoft Intune
- Managed Service Providers
- Cloud Cost Optimization
- Endpoint Management
- IT Automation
website: https://getnerdio.com/
---
