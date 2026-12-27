---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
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
  score: 31.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: dope.security Agentic Access
  operation_count: 26
  slug: dopesecurity-agentic-access
  summary_line: 26 operations · 17 acting
api_count: 1
apis:
- baseURL: https://api.flightdeck.dope.security/v1
  baseurl_source: declared
  description: Everything about authorizing calls to Flightdeck
  name: dope.security Authorization API
  phrasing_intents:
  - id: generateAccessToken
    intent: Get a Flightdeck API access token
    question: How do I get a bearer token for the Flightdeck API?
  phrasing_ops: 1
  slug: dopesecurity-authorization-api
- baseURL: https://api.flightdeck.dope.security/v1
  baseurl_source: declared
  description: Everything about your Custom Categories
  name: dope.security Custom Categories API
  phrasing_intents:
  - id: listCustomCategories
    intent: List custom categories
    question: What custom categories have I defined for URL filtering?
  - id: createCustomCategory
    intent: Create a custom category
    question: How do I define a new custom category for URL filtering?
  - id: deleteCustomCategory
    intent: Delete a custom category
    question: How do I remove a custom category and all its data?
  - id: listCustomCategoryUrls
    intent: List URLs in a custom category
    question: Which URLs are in a given custom category?
  - id: addCustomCategoryUrls
    intent: Add URLs to a custom category
    question: How do I add more URLs to an existing custom category?
  - id: overwriteCustomCategoryUrls
    intent: Replace all URLs in a custom category
    question: How do I replace every URL in a custom category with a new list?
  - id: deleteAllCustomCategoryUrls
    intent: Remove all URLs from a custom category
    question: How do I clear every URL from a custom category?
  - id: deleteCustomCategoryUrl
    intent: Remove one URL from a custom category
    question: How do I remove a single URL from a custom category?
  phrasing_ops: 8
  slug: dopesecurity-custom-categories-api
- baseURL: https://api.flightdeck.dope.security/v1
  baseurl_source: declared
  description: Everything about your endpoints
  name: dope.security Endpoints API
  phrasing_intents:
  - id: searchEndpoints
    intent: Search endpoints by device, user or email
    question: Which endpoints are running on a particular device or user?
  phrasing_ops: 1
  slug: dopesecurity-endpoints-api
- baseURL: https://api.flightdeck.dope.security/v1
  baseurl_source: declared
  description: Everything about your Policies
  name: dope.security Policies API
  phrasing_intents:
  - id: listPolicies
    intent: List policies
    question: Which policies are configured in my secure web gateway?
  - id: createPolicy
    intent: Create a policy
    question: How do I create a new policy for my secure web gateway?
  - id: deletePolicy
    intent: Delete a policy
    question: How do I delete a custom policy?
  - id: getPolicyContent
    intent: Get a policy's categories
    question: What categories and custom categories does a policy include?
  - id: updatePolicyRestrictions
    intent: Update category restrictions on a policy
    question: How do I restrict certain categories for a policy?
  - id: updatePolicyExceptions
    intent: Update user/group exceptions on a policy
    question: How do I allow a specific user or group to bypass a category restriction?
  - id: getPolicyAssignments
    intent: List users and groups assigned to a policy
    question: Who is assigned to a given policy?
  - id: updatePolicyAssignments
    intent: Assign users and groups to a policy
    question: How do I assign users or groups to a policy?
  phrasing_ops: 16
  slug: dopesecurity-policies-api
artifact_total: 21
collections:
- collection_type: open
  name: Flightdeck - dope.security - Public API specification Authorization API
  slug: open-dopesecurity-authorization-api
- collection_type: open
  name: Flightdeck - dope.security - Public API specification Authorization Custom Categories API
  slug: open-dopesecurity-custom-categories-api
- collection_type: open
  name: Flightdeck - dope.security - Public API specification Authorization Endpoints API
  slug: open-dopesecurity-endpoints-api
- collection_type: open
  name: Flightdeck - dope.security - Public API specification Authorization Policies API
  slug: open-dopesecurity-policies-api
common:
- group: commercial
  href: https://artifacts.apis.io/dopesecurity/plans/dopesecurity-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dopesecurity-plans-pricing.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/dopesecurity/overview
- group: other
  href: https://artifacts.apis.io/dopesecurity/capabilities/dopesecurity-capability-edges.yml
  title: dope.security Business Capability Map
  type: CapabilityMap
  url: capabilities/dopesecurity-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/dopesecurity/security/dopesecurity-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/dopesecurity-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://dope.security
- group: start
  title: ''
  type: DeveloperPortal
  url: https://inflight.dope.security
- group: docs
  title: ''
  type: Documentation
  url: https://inflight.dope.security
- group: docs
  title: ''
  type: APIReference
  url: https://inflight.dope.security/dope.apis/public-api-specification
- group: start
  title: ''
  type: GettingStarted
  url: https://inflight.dope.security/introducing-dope.swg/quick-start-guide
- group: company
  title: ''
  type: Blog
  url: https://dope.security/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://dope.security/pricing
- group: start
  title: ''
  type: Login
  url: https://fly.dope.security/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dope.security/legal/eula
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dope.security/legal/privacy-policy
- group: operate
  title: ''
  type: Support
  url: mailto:support@dope.security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dopesecurity
- group: operate
  title: ''
  type: StatusPage
  url: https://status.dope.security
- group: auth
  title: ''
  type: Compliance
  url: https://dope.security/legal/soc-2
- group: auth
  title: ''
  type: Security
  url: https://dope.security/.well-known/security.txt
- group: agent
  href: https://artifacts.apis.io/dopesecurity/llms/dopesecurity-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dopesecurity-llms.txt
- group: agent
  href: https://artifacts.apis.io/dopesecurity/mcp/dopesecurity-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dopesecurity-mcp.yml
- group: build
  href: https://artifacts.apis.io/dopesecurity/packages/dopesecurity-packages.yml
  title: ''
  type: Packages
  url: packages/dopesecurity-packages.yml
- group: build
  href: https://artifacts.apis.io/dopesecurity/cli/dopesecurity-cli.yml
  title: ''
  type: CLI
  url: cli/dopesecurity-cli.yml
- group: agent
  href: https://artifacts.apis.io/dopesecurity/well-known/dopesecurity-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dopesecurity-well-known.yml
- group: auth
  href: https://artifacts.apis.io/dopesecurity/well-known/dopesecurity-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dopesecurity-security.txt
- group: auth
  href: https://artifacts.apis.io/dopesecurity/authentication/dopesecurity-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dopesecurity-authentication.yml
- group: design
  href: https://artifacts.apis.io/dopesecurity/conventions/dopesecurity-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dopesecurity-conventions.yml
- group: design
  href: https://artifacts.apis.io/dopesecurity/errors/dopesecurity-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dopesecurity-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dopesecurity/lifecycle/dopesecurity-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dopesecurity-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dopesecurity/conformance/dopesecurity-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dopesecurity-conformance.yml
- group: design
  href: https://artifacts.apis.io/dopesecurity/data-model/dopesecurity-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dopesecurity-data-model.yml
- group: operate
  href: https://artifacts.apis.io/dopesecurity/changelog/dopesecurity-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dopesecurity-changelog.yml
- group: other
  href: https://artifacts.apis.io/dopesecurity/overlays/dopesecurity-flightdeck-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dopesecurity-flightdeck-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/dopesecurity/security/dopesecurity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dopesecurity-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/dopesecurity/security/dopesecurity-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dopesecurity-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/dopesecurity/agentic-access/dopesecurity-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dopesecurity-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/dopesecurity/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/dopesecurity/terms/dopesecurity-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dopesecurity-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dopesecurity/privacy/dopesecurity-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dopesecurity-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dopesecurity/compliance/dopesecurity-compliance.yml
  title: ''
  type: Attestations
  url: compliance/dopesecurity-compliance.yml
- group: other
  href: https://artifacts.apis.io/dopesecurity/eligibility/dopesecurity-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dopesecurity-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dopesecurity/ai-preferences/dopesecurity-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dopesecurity-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dopesecurity/data-license/dopesecurity-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dopesecurity-data-license.yml
created: '2026-07-17'
description: dope.security is a cybersecurity company that builds the first fly-direct Secure Web Gateway (dope.swg) — a next-generation SWG that runs security directly on the endpoint (on-device proxy, local SSL inspection, URL and category filtering, cloud application control) instead of routing traffic through a data-center stopover, alongside AI-powered Data Loss Prevention and a neural CASB (casb.neural) for shadow IT/AI discovery and data posture. Its Flightdeck partner API lets administrators manage policies, custom URL categories, URL/application bypass lists, SSL inspection, and endpoint status programmatically, and it ships an official open-source MCP server. Founded in 2021, based in Mountain View and Cork, and backed by GV.
finops:
- has_sources: true
  method: derived
  name: dope.security Finops
  primary_unit: ''
  service_category: ''
  slug: dopesecurity-finops
  template: true
image: https://fly.dope.security/DS_192x192.png
layout: provider
mcp_servers:
- description: Official open-source local MCP server for dope.security. Lets an AI assistant talk to your dope.security tenant — inspect endpoints, read and modify web policies, and curate custom URL categories. Wra
  name: dope.security MCP Server
  slug: dope-security
modified: '2026-07-18'
name: dope.security
nav: Providers
network: true
overview: 'dope.security publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Authorization API, Custom Categories API, Endpoints API, and 1 more. Tagged areas include Company, Enterprise, Security, Cybersecurity, and Secure Web Gateway.


  The dope.security catalog on APIs.io includes 1 Spectral governance ruleset.


  dope.security''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, support, CLI, and 36 more developer resources.'
plans:
- name: dope.security Plans Pricing
  plan_count: 4
  slug: dopesecurity-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: dope.security API Rules
  rule_count: 65
  severity_counts:
    error: 54
    hint: 0
    info: 2
    warn: 9
  slug: dopesecurity-rules
score:
  band: exemplar
  composite: 68.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.15
      facet: regulatory
      mean: 15.1
      score: 36.1
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 63.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.56
  coverage:
    artifact_dirs: 40
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 31.8
    contract_quality: 61.3
    developer_ergonomics: 68.0
    discoverability: 71.7
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 68.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/dopesecurity/dopesecurity-2026-07-25T212307.png
security:
- kind: authentication
  name: dope.security Authentication
  slug: dopesecurity-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: dope.security Domain Security
  slug: dopesecurity-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: dope.security Vulnerability Disclosure
  slug: dopesecurity-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: dope.security Trust Center
  slug: dopesecurity-trust-center
  summary_line: SOC 2 Type II, GDPR
skill_count: 4
skills:
- name: Audit the endpoint fleet
  slug: dopesecurity-audit-endpoints
  url: https://artifacts.apis.io/dopesecurity/skills/dopesecurity-audit-endpoints.md
- name: Authenticate to the Flightdeck API
  slug: dopesecurity-authenticate
  url: https://artifacts.apis.io/dopesecurity/skills/dopesecurity-authenticate.md
- name: Configure a web policy
  slug: dopesecurity-configure-web-policy
  url: https://artifacts.apis.io/dopesecurity/skills/dopesecurity-configure-web-policy.md
- name: Curate custom URL categories
  slug: dopesecurity-manage-custom-categories
  url: https://artifacts.apis.io/dopesecurity/skills/dopesecurity-manage-custom-categories.md
slug: dopesecurity
tags:
- Company
- Enterprise
- Security
- Cybersecurity
- Secure Web Gateway
- SASE
- SSE
- Data Loss Prevention
- CASB
- Endpoint Security
website: https://dope.security
---
