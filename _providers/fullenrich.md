---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 63.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: FullEnrich Agentic Access
  operation_count: 10
  slug: fullenrich-agentic-access
  summary_line: 10 operations · 4 acting
api_count: 1
apis:
- baseURL: https://app.fullenrich.com/api/v2
  baseurl_source: declared
  description: Check the workspace credit balance before spending, and validate that an API key is active. Both operations are free.
  name: FullEnrich Account API
  phrasing_intents:
  - id: checkKey
    intent: Check whether my API key is valid
    question: Is my API key still valid?
  - id: getAccountCredits
    intent: Check my workspace credit balance
    question: How many credits do I have left in my workspace?
  phrasing_ops: 2
  slug: fullenrich-account-api
- description: First-party remote Model Context Protocol server exposing 13 tools for B2B contact and company search, waterfall enrichment, and CSV/JSON export. Streamable HTTP transport with browser OAuth against a
  name: FullEnrich MCP Server
  slug: fullenrich-mcp-server
- baseURL: https://app.fullenrich.com/api/v2
  baseurl_source: declared
  description: The Company API from FullEnrich — 2 operation(s) for company.
  name: FullEnrich Company API
  phrasing_intents:
  - id: postCompanySearch
    intent: Search companies by name, domain or industry
    question: How do I find companies whose names contain a word?
  - id: postCompanyLookup
    intent: Look up a company by domain or network ID
    question: How do I find one company's profile from its website domain?
  phrasing_ops: 2
  slug: fullenrich-company-api
- baseURL: https://app.fullenrich.com/api/v2
  baseurl_source: declared
  description: The Contact API from FullEnrich — 4 operation(s) for contact.
  name: FullEnrich Contact API
  phrasing_intents:
  - id: postContactBulkEnrich
    intent: Enrich many contacts with emails and phone numbers
    question: How do I bulk enrich a list of company contacts with emails and phone numbers?
  - id: GetContactBulkEnrichByID
    intent: Get results of a bulk contact enrichment
    question: Where do I get the enriched emails and phone numbers after a bulk contact enrichment?
  - id: postContactBulkReverseEmail
    intent: Bulk reverse-lookup emails to find contacts
    question: How do I find the people behind a list of company emails?
  - id: GetContactBulkReverseEmailByID
    intent: Get results of a bulk reverse email lookup
    question: Where do I get the contacts found from a bulk reverse email lookup?
  phrasing_ops: 4
  slug: fullenrich-contact-api
- baseURL: https://app.fullenrich.com/api/v2
  baseurl_source: declared
  description: The People API from FullEnrich — 2 operation(s) for people.
  name: FullEnrich People API
  phrasing_intents:
  - id: postPeopleSearch
    intent: Search people by company and title
    question: How do I find the C-level people at a software company?
  - id: postPeopleLookup
    intent: Look up a person by name and company
    question: Can I find one person's profile from their full name and company?
  phrasing_ops: 2
  slug: fullenrich-people-api
artifact_total: 32
asyncapis:
- description: ''
  name: Fullenrich Webhooks
  slug: fullenrich-webhooks
collections:
- collection_type: open
  name: FullEnrich Account API
  slug: open-fullenrich-account-api
- collection_type: open
  name: FullEnrich Account Contact Enrichment API
  slug: open-fullenrich-contact-enrichment-api
- collection_type: open
  name: FullEnrich Account Reverse Email Lookup API
  slug: open-fullenrich-reverse-email-lookup-api
- collection_type: open
  name: FullEnrich API
  slug: open-fullenrich
common:
- group: other
  href: https://artifacts.apis.io/fullenrich/capabilities/fullenrich-capability-edges.yml
  title: FullEnrich Business Capability Map
  type: CapabilityMap
  url: capabilities/fullenrich-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/fullenrich/overlays/fullenrich-contact-enrichment-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fullenrich-contact-enrichment-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/fullenrich/overlays/fullenrich-reverse-email-lookup-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fullenrich-reverse-email-lookup-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/fullenrich/overlays/fullenrich-search-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fullenrich-search-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/fullenrich/overlays/fullenrich-lookup-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fullenrich-lookup-api-overlay.yaml
- group: docs
  href: https://artifacts.apis.io/fullenrich/openapi/_original/fullenrich-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/fullenrich-openapi.yml
- group: agent
  href: https://artifacts.apis.io/fullenrich/mcp/fullenrich-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fullenrich-mcp.yml
- group: build
  href: https://artifacts.apis.io/fullenrich/mcp/fullenrich-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/fullenrich-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/fullenrich/a2a/fullenrich-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/fullenrich-a2a.yml
- group: agent
  href: https://artifacts.apis.io/fullenrich/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/fullenrich/llms/fullenrich-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fullenrich-llms.txt
- group: agent
  href: https://artifacts.apis.io/fullenrich/well-known/fullenrich-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fullenrich-well-known.yml
- group: auth
  href: https://artifacts.apis.io/fullenrich/authentication/fullenrich-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fullenrich-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fullenrich/scopes/fullenrich-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/fullenrich-scopes.yml
- group: design
  href: https://artifacts.apis.io/fullenrich/conventions/fullenrich-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fullenrich-conventions.yml
- group: design
  href: https://artifacts.apis.io/fullenrich/errors/fullenrich-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fullenrich-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fullenrich/data-model/fullenrich-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fullenrich-data-model.yml
- group: design
  href: https://artifacts.apis.io/fullenrich/asyncapi/fullenrich-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fullenrich-webhooks.yml
- group: design
  href: https://artifacts.apis.io/fullenrich/lifecycle/fullenrich-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fullenrich-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fullenrich.com
- group: start
  href: https://artifacts.apis.io/fullenrich/sandbox/fullenrich-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/fullenrich-sandbox.yml
- group: build
  href: https://artifacts.apis.io/fullenrich/packages/fullenrich-packages.yml
  title: ''
  type: Packages
  url: packages/fullenrich-packages.yml
- group: design
  href: https://artifacts.apis.io/fullenrich/conformance/fullenrich-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fullenrich-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://fullenrich.com/trust
- group: auth
  href: https://artifacts.apis.io/fullenrich/security/fullenrich-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fullenrich-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/FullEnrich/fullenrich-skills/blob/HEAD/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/fullenrich/security/fullenrich-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fullenrich-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fullenrich/security/fullenrich-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fullenrich-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/fullenrich/agentic-access/fullenrich-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fullenrich-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/fullenrich/plans/fullenrich-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fullenrich-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fullenrich/rate-limits/fullenrich-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fullenrich-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fullenrich/finops/fullenrich-finops.yml
  title: ''
  type: FinOps
  url: finops/fullenrich-finops.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.fullenrich.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fullenrich.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.fullenrich.com/api/v2/general/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.fullenrich.com/api/v2/implement-in-product/getting-started
- group: operate
  title: ''
  type: Support
  url: https://help.fullenrich.com
- group: company
  title: ''
  type: Blog
  url: https://fullenrich.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FullEnrich
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fullenrich
- group: company
  title: ''
  type: Website
  url: https://fullenrich.com
- group: commercial
  title: ''
  type: Pricing
  url: https://fullenrich.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.fullenrich.com/app/signUp
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fullenrich.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fullenrich.com/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: mailto:support@fullenrich.com
- group: commercial
  href: https://artifacts.apis.io/fullenrich/terms/fullenrich-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fullenrich-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fullenrich/privacy/fullenrich-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fullenrich-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fullenrich/compliance/fullenrich-compliance.yml
  title: ''
  type: Attestations
  url: compliance/fullenrich-compliance.yml
- group: other
  href: https://artifacts.apis.io/fullenrich/eligibility/fullenrich-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fullenrich-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/fullenrich/data-license/fullenrich-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fullenrich-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/fullenrich/fullenrich-skills
created: '2026-07-01'
description: FullEnrich is a B2B contact enrichment platform that finds verified business emails, personal emails and mobile phone numbers by running a waterfall across 25+ data vendors, billing credits only when data is found and passes verification. Its v2 REST API covers four surfaces — asynchronous bulk contact enrichment, bulk reverse email lookup, and synchronous people/company search and lookup across 800M people and 50M companies. Alongside the REST API it operates a first-party remote MCP server with 13 tools, publishes nine MIT-licensed Agent Skills, serves an A2A agent card, and maintains a machine-readable pricing document written for AI agents to read.
finops:
- has_sources: true
  method: derived
  name: FullEnrich Finops
  primary_unit: credits
  service_category: ''
  slug: fullenrich-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fullenrich.png
layout: provider
mcp_servers:
- description: FullEnrich operates a first-party remote MCP server that exposes B2B contact and company search, waterfall enrichment, and CSV/JSON export to MCP-capable agents. Transport is Streamable HTTP; authenti
  name: FullEnrich MCP Server
  slug: fullenrich
modified: '2026-08-14'
name: FullEnrich
nav: Providers
network: true
overview: 'FullEnrich publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Account API, Company API, Contact API, and 2 more. Tagged areas include B2B Data, Contact Enrichment, Email Finder, Phone Finder, and Waterfall Enrichment.


  The FullEnrich catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  FullEnrich''s developer surface includes authentication, sandbox, documentation, API reference, getting-started guide, support, engineering blog, and 45 more developer resources.'
plans:
- name: FullEnrich Plans Pricing
  plan_count: 4
  slug: fullenrich-plans-pricing
- name: FullEnrich Price Estimates
  plan_count: 0
  slug: fullenrich-price-estimates
random_paper: 28
rate_limits:
- limit_count: 4
  name: FullEnrich Rate Limits
  slug: fullenrich-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: FullEnrich API Rules
  rule_count: 52
  severity_counts:
    error: 48
    hint: 0
    info: 3
    warn: 1
  slug: fullenrich-rules
scopes:
- name: FullEnrich Scopes
  scope_count: 14
  slug: fullenrich-scopes
  summary_line: 14 scopes · authorizationCode/clientCredentials
score:
  band: strong
  composite: 66.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.78
      facet: regulatory
      mean: 15.1
      score: 47.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.21
  coverage:
    artifact_dirs: 42
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 31.8
    contract_quality: 66.9
    developer_ergonomics: 43.0
    discoverability: 75.0
    operational_transparency: 61.9
  previous_composite: 66.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 47.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fullenrich/fullenrich-2026-07-25T215257.png
security:
- kind: authentication
  name: FullEnrich Authentication
  slug: fullenrich-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: FullEnrich Domain Security
  slug: fullenrich-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: FullEnrich Vulnerability Disclosure
  slug: fullenrich-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: FullEnrich Trust Center
  slug: fullenrich-trust-center
  summary_line: SOC 2 Type II, GDPR, CCPA
skill_count: 10
skills:
- name: full-crm
  slug: fullenrich-full-crm
  url: https://artifacts.apis.io/fullenrich/skills/fullenrich-full-crm.md
- name: full-csv
  slug: fullenrich-full-csv
  url: https://artifacts.apis.io/fullenrich/skills/fullenrich-full-csv.md
- name: Full Enrich
  slug: fullenrich-full-enrich
  url: https://artifacts.apis.io/fullenrich/skills/fullenrich-full-enrich.md
- name: full-lookalike
  slug: fullenrich-full-lookalike
  url: https://artifacts.apis.io/fullenrich/skills/fullenrich-full-lookalike.md
- name: full-meeting
  slug: fullenrich-full-meeting
  url: https://artifacts.apis.io/fullenrich/skills/fullenrich-full-meeting.md
- name: full-org
  slug: fullenrich-full-org
  url: https://artifacts.apis.io/fullenrich/skills/fullenrich-full-org.md
- name: full-outreach
  slug: fullenrich-full-outreach
  url: https://artifacts.apis.io/fullenrich/skills/fullenrich-full-outreach.md
- name: full-prospecting
  slug: fullenrich-full-prospecting
  url: https://artifacts.apis.io/fullenrich/skills/fullenrich-full-prospecting.md
- name: full-sequence
  slug: fullenrich-full-sequence
  url: https://artifacts.apis.io/fullenrich/skills/fullenrich-full-sequence.md
- name: full-talent
  slug: fullenrich-full-talent
  url: https://artifacts.apis.io/fullenrich/skills/fullenrich-full-talent.md
slug: fullenrich
tags:
- B2B Data
- Contact Enrichment
- Email Finder
- Phone Finder
- Waterfall Enrichment
- Sales Intelligence
- People Search
- Company Search
- Reverse Email Lookup
- A2A
- Data Enrichment
website: https://fullenrich.com
---
