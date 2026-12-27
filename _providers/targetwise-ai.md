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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: targetwise-ai Agentic Access
  operation_count: 12
  slug: targetwise-ai-agentic-access
  summary_line: 12 operations · 4 acting
api_count: 1
apis:
- baseURL: https://targetwise.ai
  baseurl_source: declared
  description: Free authenticated account-status checks.
  name: targetwise-ai Account API
  phrasing_intents:
  - id: targetwise_account_status
    intent: Check free workspace allowances and balance
    question: How many free email and phone results remain on my workspace?
  phrasing_ops: 1
  slug: targetwise-ai-account-api
- baseURL: https://targetwise.ai
  baseurl_source: declared
  description: Resolve company form fields.
  name: targetwise-ai Autocomplete API
  phrasing_intents:
  - id: targetwise_autocomplete_company
    intent: Resolve a company profile from its name or website
    question: How do I fill in a company's address and registration details from just its name?
  phrasing_ops: 1
  slug: targetwise-ai-autocomplete-api
- baseURL: https://targetwise.ai
  baseurl_source: declared
  description: Bounded company identity search.
  name: targetwise-ai Companies API
  phrasing_intents:
  - id: targetwise_find_companies
    intent: Find companies by name, website or registration number
    question: How do I find a company by its registration number?
  phrasing_ops: 1
  slug: targetwise-ai-companies-api
- baseURL: https://targetwise.ai
  baseurl_source: declared
  description: Bounded employee search and selective contact details.
  name: targetwise-ai Employees API
  phrasing_intents:
  - id: targetwise_search_employees
    intent: Search employees
    question: How do I find employees by name, job title or department?
  - id: targetwise_get_employee
    intent: Get an employee's details
    question: How do I get the work email of an employee I found?
  phrasing_ops: 2
  slug: targetwise-ai-employees-api
- baseURL: https://targetwise.ai
  baseurl_source: declared
  description: Normalize one selected company or known contact.
  name: targetwise-ai Enrichment API
  phrasing_intents:
  - id: targetwise_enrich_company
    intent: Enrich a company profile
    question: Can I get a normalized company profile from its website or LinkedIn?
  - id: targetwise_enrich_contact
    intent: Find a contact's email and phone
    question: How do I find a person's work email and phone from their LinkedIn profile?
  phrasing_ops: 2
  slug: targetwise-ai-enrichment-api
- baseURL: https://targetwise.ai
  baseurl_source: declared
  description: Bounded candidate discovery. Search before enriching.
  name: targetwise-ai Prospecting API
  phrasing_intents:
  - id: targetwise_search_companies
    intent: Find company prospects
    question: Which companies match my firmographic filters?
  - id: targetwise_search_contacts
    intent: Find contacts at known domains
    question: Can I get contact candidates for specific company domains?
  phrasing_ops: 2
  slug: targetwise-ai-prospecting-api
- baseURL: https://targetwise.ai
  baseurl_source: declared
  description: Resolve one specific field or permitted business email.
  name: targetwise-ai Resolution API
  phrasing_intents:
  - id: targetwise_find_work_email
    intent: Find a person's work email
    question: Can I get a professional work email for someone from their LinkedIn profile?
  - id: targetwise_find_phone
    intent: Find a person's business phone
    question: Can I get a business phone number for someone without revealing their email?
  - id: targetwise_reverse_email_lookup
    intent: Resolve a business email to identity
    question: Can I enrich a business email with the person's role and company?
  phrasing_ops: 3
  slug: targetwise-ai-resolution-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/targetwise-ai/capabilities/targetwise-ai-capability-edges.yml
  title: targetwise-ai Business Capability Map
  type: CapabilityMap
  url: capabilities/targetwise-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/targetwise-ai/agentic-access/targetwise-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/targetwise-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/targetwise-ai/rules/targetwise-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/targetwise-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/targetwise-ai/json-ld/targetwise-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/targetwise-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/targetwise-ai/vocabulary/targetwise-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/targetwise-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/targetwise-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/targetwise-ai/data-model/targetwise-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/targetwise-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/targetwise-ai/errors/targetwise-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/targetwise-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/targetwise-ai/conformance/targetwise-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/targetwise-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/targetwise-ai/llms/targetwise-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/targetwise-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/targetwise-ai/well-known/targetwise-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/targetwise-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/targetwise-ai/hosts/targetwise-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/targetwise-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/targetwise-ai/vendors/targetwise-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/targetwise-ai-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://targetwise.ai/trust
- group: auth
  href: https://artifacts.apis.io/targetwise-ai/authentication/targetwise-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/targetwise-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/targetwise-ai/security/targetwise-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/targetwise-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://targetwise.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://targetwise.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://targetwise.ai/developers
- group: docs
  title: ''
  type: APIReference
  url: https://targetwise.ai/developers/api
- group: start
  title: ''
  type: GettingStarted
  url: https://targetwise.ai/developers/quickstart
- group: operate
  title: ''
  type: Support
  url: https://targetwise.ai/company/contact
- group: company
  title: ''
  type: Blog
  url: https://targetwise.ai/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://targetwise.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://targetwise.ai/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://targetwise.ai/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://targetwise.ai/legal/privacy
- group: commercial
  href: https://artifacts.apis.io/targetwise-ai/terms/targetwise-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/targetwise-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/targetwise-ai/privacy/targetwise-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/targetwise-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/targetwise-ai/eligibility/targetwise-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/targetwise-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/targetwise-ai/ai-preferences/targetwise-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/targetwise-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/targetwise-ai/data-license/targetwise-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/targetwise-ai-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://targetwise.ai/api/mcp
  - status: 200
    url: https://targetwise.ai/
  reason: partner-login
  state: gated
created: '2026-10-31'
description: TargetWise provides B2B contact data enrichment through a REST API and MCP, delivering work email addresses, business phone numbers, and company information by aggregating over 15 specialist data sources. The platform enables software, automation, and AI agents to enrich leads and CRM records with accurate, normalized contact data, offering waterfall enrichment, company context, and reverse‑email lookup capabilities.
image: https://targetwise.ai/opengraph-image.png?3d6d3b838f3a1e40
json_schemas:
- name: AccountStatus
  property_count: 16
  slug: targetwise-ai-account-status
jsonld:
- class_count: 2
  name: Targetwise Ai Context
  property_count: 17
  slug: targetwise-ai-context
layout: provider
modified: '2026-10-31'
name: targetwise-ai
nav: Providers
network: true
overview: 'targetwise-ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Autocomplete API, Companies API, and 4 more. Tagged areas include B2B, Data Enrichment, MCP, and Software-as-a-Service.


  The targetwise-ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  targetwise-ai''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 25 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: targetwise-ai API Rules
  rule_count: 17
  severity_counts:
    error: 16
    hint: 0
    info: 1
    warn: 0
  slug: targetwise-ai-rules
score:
  band: developing
  composite: 49.7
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
    base: 49.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.71
  coverage:
    artifact_dirs: 32
    catalog_earned: 50.4
    catalog_earned_first_party: 0.0
    catalog_gap: 64.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 19.7
    contract_quality: 65.3
    developer_ergonomics: 62.1
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: unknown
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
screenshot: https://apis.io/screenshots/targetwise-ai/targetwise-ai-2026-11-03T144322.png
security:
- kind: authentication
  name: targetwise-ai Authentication
  slug: targetwise-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: targetwise-ai Domain Security
  slug: targetwise-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: company-enrichment
  slug: targetwise-ai-company-enrichment
  url: https://artifacts.apis.io/targetwise-ai/skills/targetwise-ai-company-enrichment.md
- name: find-work-email
  slug: targetwise-ai-find-work-email
  url: https://artifacts.apis.io/targetwise-ai/skills/targetwise-ai-find-work-email.md
- name: reverse-email-lookup
  slug: targetwise-ai-reverse-email-lookup
  url: https://artifacts.apis.io/targetwise-ai/skills/targetwise-ai-reverse-email-lookup.md
- name: search-companies
  slug: targetwise-ai-search-companies
  url: https://artifacts.apis.io/targetwise-ai/skills/targetwise-ai-search-companies.md
slug: targetwise-ai
tags:
- B2B
- Data Enrichment
- MCP
- Software-as-a-Service
website: https://targetwise.ai/
---
