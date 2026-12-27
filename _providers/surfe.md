---
access_model:
  confidence: high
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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Surfe Agentic Access
  operation_count: 10
  slug: surfe-agentic-access
  summary_line: 10 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.surfe.com/v2
  baseurl_source: declared
  description: Credit balance and account utilities.
  name: Surfe Account API
  phrasing_intents:
  - id: getCredits
    intent: Check remaining credit balance
    question: How many Surfe credits do I have left?
  phrasing_ops: 1
  slug: surfe-account-api
- baseURL: https://api.surfe.com/v2
  baseurl_source: declared
  description: Search and enrich organizations.
  name: Surfe Companies API
  phrasing_intents:
  - id: searchCompanies
    intent: Search companies matching ICP filters
    question: How do I find companies in a given industry with a certain employee count?
  - id: startCompanyEnrichment
    intent: Start a bulk company enrichment job
    question: Can I enrich a list of company domains with firmographic data in bulk?
  - id: getCompanyEnrichment
    intent: Get a company enrichment job's results
    question: Has my company enrichment job finished yet?
  phrasing_ops: 3
  slug: surfe-companies-api
- baseURL: https://api.surfe.com/v2
  baseurl_source: declared
  description: Search and enrich individual contacts.
  name: Surfe People API
  phrasing_intents:
  - id: searchPeople
    intent: Search people by persona and company filters
    question: How do I find prospects by job title and seniority at companies in a certain industry?
  - id: startPeopleEnrichment
    intent: Start a bulk people enrichment job
    question: How do I get verified emails and mobile numbers for a list of LinkedIn profiles?
  - id: getPeopleEnrichment
    intent: Get a people enrichment job's results
    question: Is my contact enrichment job completed yet?
  - id: findPeopleByEmail
    intent: Look up people from email addresses
    question: Can I look up who owns an email address and what company they work for?
  phrasing_ops: 4
  slug: surfe-people-api
- baseURL: https://api.surfe.com/v2
  baseurl_source: declared
  description: ICP definition and lookalike account recommendations.
  name: Surfe Recommendations API
  phrasing_intents:
  - id: upsertICP
    intent: Create or update the ideal customer profile
    question: How do I define my ideal customer profile for lookalike recommendations?
  - id: fetchRecommendations
    intent: Get lookalike account recommendations
    question: Which new accounts look like my best-fit customers?
  phrasing_ops: 2
  slug: surfe-recommendations-api
artifact_total: 26
asyncapis:
- description: ''
  name: Surfe Webhooks
  slug: surfe-webhooks
collections:
- collection_type: open
  name: Surfe Account API
  slug: open-surfe-account-api
- collection_type: open
  name: Surfe Account Companies API
  slug: open-surfe-companies-api
- collection_type: open
  name: Surfe Account People API
  slug: open-surfe-people-api
- collection_type: open
  name: Surfe Account Recommendations API
  slug: open-surfe-recommendations-api
- collection_type: open
  name: Surfe API
  slug: open-surfe
common:
- group: other
  href: https://artifacts.apis.io/surfe/capabilities/surfe-capability-edges.yml
  title: Surfe Business Capability Map
  type: CapabilityMap
  url: capabilities/surfe-capability-edges.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/surfe
- group: company
  title: ''
  type: Website
  url: https://surfe.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.surfe.com/
- group: commercial
  href: https://artifacts.apis.io/surfe/plans/surfe-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/surfe-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/surfe/rate-limits/surfe-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/surfe-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/surfe/finops/surfe-finops.yml
  title: ''
  type: FinOps
  url: finops/surfe-finops.yml
- group: agent
  href: https://artifacts.apis.io/surfe/agentic-access/surfe-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/surfe-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/surfe/security/surfe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/surfe-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/surfe/authentication/surfe-authentication.yml
  title: ''
  type: Authentication
  url: authentication/surfe-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://www.surfe.com/blog/feed/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.surfe.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.surfe.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.surfe.com/
- group: operate
  title: ''
  type: Support
  url: https://intercom.help/surfe/en/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/surfe
- group: commercial
  title: ''
  type: Pricing
  url: https://www.surfe.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.surfe.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.surfe.com/sign-in
- group: commercial
  title: Terms and Conditions - API
  type: TermsOfService
  url: https://www.surfe.com/terms-and-conditions-api/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.surfe.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.surfe.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.surfe.com/changelog
- group: operate
  href: https://artifacts.apis.io/surfe/changelog/surfe-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/surfe-changelog.yml
- group: design
  href: https://artifacts.apis.io/surfe/lifecycle/surfe-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/surfe-lifecycle.yml
- group: auth
  title: Security policy (vulnerability reporting)
  type: Security
  url: https://github.com/Surfe/surfer/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/surfe/security/surfe-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/surfe-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/surfe/security/surfe-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/surfe-trust-center.yml
- group: auth
  title: ISO 27001 certified, GDPR compliant
  type: Compliance
  url: https://www.surfe.com/security/
- group: design
  href: https://artifacts.apis.io/surfe/conformance/surfe-conformance.yml
  title: ''
  type: Conformance
  url: conformance/surfe-conformance.yml
- group: design
  href: https://artifacts.apis.io/surfe/conventions/surfe-conventions.yml
  title: ''
  type: Conventions
  url: conventions/surfe-conventions.yml
- group: design
  href: https://artifacts.apis.io/surfe/errors/surfe-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/surfe-problem-types.yml
- group: design
  href: https://artifacts.apis.io/surfe/data-model/surfe-data-model.yml
  title: ''
  type: DataModel
  url: data-model/surfe-data-model.yml
- group: build
  href: https://artifacts.apis.io/surfe/packages/surfe-packages.yml
  title: ''
  type: Packages
  url: packages/surfe-packages.yml
- group: build
  href: https://artifacts.apis.io/surfe/cli/surfe-cli.yml
  title: ''
  type: CLI
  url: cli/surfe-cli.yml
- group: agent
  href: https://artifacts.apis.io/surfe/well-known/surfe-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/surfe-well-known.yml
- group: agent
  href: https://artifacts.apis.io/surfe/mcp/surfe-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/surfe-mcp.yml
- group: build
  href: https://artifacts.apis.io/surfe/mcp/surfe-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/surfe-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/surfe/scopes/surfe-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/surfe-scopes.yml
- group: design
  href: https://artifacts.apis.io/surfe/asyncapi/surfe-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/surfe-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/surfe/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/surfe/llms/surfe-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/surfe-llms.txt
- group: commercial
  href: https://artifacts.apis.io/surfe/terms/surfe-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/surfe-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/surfe/privacy/surfe-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/surfe-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/surfe/compliance/surfe-compliance.yml
  title: ''
  type: Attestations
  url: compliance/surfe-compliance.yml
- group: other
  href: https://artifacts.apis.io/surfe/eligibility/surfe-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/surfe-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/surfe/ai-preferences/surfe-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/surfe-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/surfe/data-license/surfe-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/surfe-data-license.yml
created: '2026-07-01'
description: Surfe (formerly Leadjet) is a B2B contact-data and sales-intelligence platform that syncs LinkedIn prospects into the CRM and exposes an API for people and company search plus enrichment. The Surfe API returns verified business emails and mobile phone numbers, company firmographics, and lookalike account recommendations, billed against a credit-based model.
finops:
- has_sources: true
  method: derived
  name: Surfe Finops
  primary_unit: user
  service_category: ''
  slug: surfe-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/surfe.png
layout: provider
mcp_servers:
- description: Surfe publishes a hosted, remote MCP server (labelled Beta in its own docs) at https://mcp.eu.surfe.com/mcp. It is a URL an MCP client POSTs to — there is no npx/stdio package to install — and it expo
  name: Surfe MCP Server
  slug: surfe
modified: '2026-08-13'
name: Surfe
nav: Providers
network: true
overview: 'Surfe publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Companies API, People API, and 1 more. Tagged areas include B2B Data, Contact Data, Sales Intelligence, Data Enrichment, and Lead Generation.


  The Surfe catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Surfe''s developer surface includes documentation, authentication, engineering blog, API reference, getting-started guide, support, pricing, and 41 more developer resources.'
plans:
- name: Surfe Plans Pricing
  plan_count: 8
  slug: surfe-plans-pricing
- name: Surfe Price Estimates
  plan_count: 0
  slug: surfe-price-estimates
random_paper: 29
rate_limits:
- limit_count: 10
  name: Surfe Rate Limits
  slug: surfe-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Surfe API Rules
  rule_count: 61
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 2
  slug: surfe-rules
scopes:
- name: Surfe Scopes
  scope_count: 1
  slug: surfe-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: exemplar
  composite: 74.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.29
      facet: regulatory
      mean: 15.1
      score: 43.7
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 68.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.19
  coverage:
    artifact_dirs: 43
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 31.8
    contract_quality: 58.9
    developer_ergonomics: 62.2
    discoverability: 75.0
    operational_transparency: 76.2
  previous_composite: 74.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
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
    score: 43.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/surfe/surfe-2026-08-17T080426.png
security:
- kind: authentication
  name: Surfe Authentication
  slug: surfe-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Surfe Domain Security
  slug: surfe-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Surfe Vulnerability Disclosure
  slug: surfe-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Surfe Trust Center
  slug: surfe-trust-center
  summary_line: ISO 27001, GDPR
skill_count: 4
skills:
- name: surfe-enrich-people-bulk
  slug: surfe-enrich-people-bulk
  url: https://artifacts.apis.io/surfe/skills/surfe-enrich-people-bulk.md
- name: surfe-icp-lookalike-recommendations
  slug: surfe-icp-lookalike-recommendations
  url: https://artifacts.apis.io/surfe/skills/surfe-icp-lookalike-recommendations.md
- name: surfe-search-and-qualify-accounts
  slug: surfe-search-and-qualify-accounts
  url: https://artifacts.apis.io/surfe/skills/surfe-search-and-qualify-accounts.md
- name: surfer-cli-agent-prompt
  slug: surfe-surfer-cli-agent-prompt
  url: https://artifacts.apis.io/surfe/skills/surfe-surfer-cli-agent-prompt.md
slug: surfe
tags:
- B2B Data
- Contact Data
- Sales Intelligence
- Data Enrichment
- Lead Generation
- CRM
- Prospecting
website: https://surfe.com
---
