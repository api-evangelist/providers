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
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: UpLead Agentic Access
  operation_count: 21
  slug: uplead-agentic-access
  summary_line: 21 operations · 8 acting
api_count: 1
apis:
- baseURL: https://api.uplead.com/v2/
  baseurl_source: declared
  description: Account and credit management.
  name: UpLead Account API
  phrasing_intents:
  - id: getCredits
    intent: Check my remaining API credit balance
    question: How many API credits do I have left on my account?
  phrasing_ops: 1
  slug: uplead-account-api
- baseURL: https://api.uplead.com/v2/
  baseurl_source: declared
  description: Combined person and company lookup.
  name: UpLead Combined API
  phrasing_intents:
  - id: combinedSearchGet
    intent: Look up a person and their company by email
    question: Can I get a person's profile along with their company details in one call?
  - id: combinedSearchPost
    intent: Look up a person and company by email (POST)
    question: Is there a POST form of the combined person and company lookup?
  phrasing_ops: 2
  slug: uplead-combined-api
- baseURL: https://api.uplead.com/v2/
  baseurl_source: declared
  description: Company search and enrichment operations.
  name: UpLead Company API
  phrasing_intents:
  - id: companySearchGet
    intent: Look up a company by domain, name or ID
    question: How do I get enriched company data for a company by its domain?
  - id: companySearchPost
    intent: Look up a company by domain, name or ID (POST)
    question: Can I submit a company lookup in a POST body instead of query parameters?
  - id: companyNameToDomainGet
    intent: Find a company's domain from its name
    question: What is the primary domain for a company by its name?
  - id: companyNameToDomainPost
    intent: Find a company's domain from its name (POST)
    question: Can I send the company name to resolve its domain in a POST body?
  - id: getCompanyLogo
    intent: Get a company's logo by domain
    question: How do I get a company's logo image from its domain?
  phrasing_ops: 5
  slug: uplead-company-api
- baseURL: https://api.uplead.com/v2/
  baseurl_source: declared
  description: Contact list management operations.
  name: UpLead Lists API
  phrasing_intents:
  - id: getLists
    intent: List my contact lists
    question: Which contact lists exist in my account?
  - id: createList
    intent: Create a contact list
    question: How do I create a new list to store contacts?
  - id: getList
    intent: Get a contact list
    question: What is in one of my contact lists?
  - id: deleteList
    intent: Delete a contact list
    question: How do I delete a contact list I no longer need?
  - id: getListContacts
    intent: List contacts in a list
    question: Which contacts are in a particular list?
  - id: addContactsToList
    intent: Add contacts to a list
    question: How do I add existing contacts to a list?
  - id: deleteContactsFromList
    intent: Remove contacts from a list
    question: How do I take contacts out of a list?
  phrasing_ops: 7
  slug: uplead-lists-api
- baseURL: https://api.uplead.com/v2/
  baseurl_source: declared
  description: Person/contact search and enrichment operations.
  name: UpLead Person API
  phrasing_intents:
  - id: personSearchGet
    intent: Look up a person by email or name and domain
    question: Can I find a contact's profile by their email address?
  - id: personSearchPost
    intent: Search for a person by email or name and domain (POST)
    question: Can I send a person lookup by email in a POST body?
  phrasing_ops: 2
  slug: uplead-person-api
- baseURL: https://api.uplead.com/v2/
  baseurl_source: declared
  description: Prospector search operations for discovering contacts.
  name: UpLead Prospector API
  phrasing_intents:
  - id: prospectorSearch
    intent: Find people at a company by domain
    question: How do I find the sales director at a company from its website?
  - id: prospectorProSearch
    intent: Search people across many companies
    question: How do I find people in a specific industry across several companies?
  phrasing_ops: 2
  slug: uplead-prospector-api
- baseURL: https://api.uplead.com/v2/
  baseurl_source: declared
  description: Reference data lookups.
  name: UpLead Reference API
  phrasing_intents:
  - id: searchIndustriesGet
    intent: Search the industry database
    question: Which industry codes can I use to filter my prospecting search?
  phrasing_ops: 1
  slug: uplead-reference-api
- baseURL: https://api.uplead.com/v2/
  baseurl_source: declared
  description: General search operations.
  name: UpLead Search API
  phrasing_intents:
  - id: quickSearch
    intent: Search contacts or companies
    question: How do I find a contact or company by name or domain?
  phrasing_ops: 1
  slug: uplead-search-api
artifact_total: 37
collections:
- collection_type: open
  name: UpLead Account API
  slug: open-uplead-account-api
- collection_type: open
  name: UpLead Account Combined API
  slug: open-uplead-combined-api
- collection_type: open
  name: UpLead Account Company API
  slug: open-uplead-company-api
- collection_type: open
  name: UpLead Account Lists API
  slug: open-uplead-lists-api
- collection_type: open
  name: UpLead Account Person API
  slug: open-uplead-person-api
- collection_type: open
  name: UpLead Account Prospector API
  slug: open-uplead-prospector-api
- collection_type: open
  name: UpLead Account Reference API
  slug: open-uplead-reference-api
- collection_type: open
  name: UpLead Account Search API
  slug: open-uplead-search-api
common:
- group: other
  href: https://artifacts.apis.io/uplead/capabilities/uplead-capability-edges.yml
  title: UpLead Business Capability Map
  type: CapabilityMap
  url: capabilities/uplead-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/uplead/agentic-access/uplead-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/uplead-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/uplead/security/uplead-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uplead-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/uplead/authentication/uplead-authentication.yml
  title: ''
  type: Authentication
  url: authentication/uplead-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.uplead.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.uplead.com/
- group: company
  title: ''
  type: Blog
  url: https://www.uplead.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.uplead.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.uplead.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/uplead-com/
- group: other
  title: ''
  type: X
  url: https://x.com/UpLeadHQ
- group: commercial
  href: https://artifacts.apis.io/uplead/plans/uplead-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/uplead-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/uplead/rate-limits/uplead-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/uplead-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/uplead/finops/uplead-finops.yml
  title: ''
  type: FinOps
  url: finops/uplead-finops.yml
- group: build
  href: https://artifacts.apis.io/uplead/packages/uplead-packages.yml
  title: ''
  type: Packages
  url: packages/uplead-packages.yml
- group: design
  href: https://artifacts.apis.io/uplead/conventions/uplead-conventions.yml
  title: ''
  type: Conventions
  url: conventions/uplead-conventions.yml
- group: design
  href: https://artifacts.apis.io/uplead/errors/uplead-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/uplead-problem-types.yml
- group: design
  href: https://artifacts.apis.io/uplead/data-model/uplead-data-model.yml
  title: ''
  type: DataModel
  url: data-model/uplead-data-model.yml
- group: design
  href: https://artifacts.apis.io/uplead/conformance/uplead-conformance.yml
  title: ''
  type: Conformance
  url: conformance/uplead-conformance.yml
- group: design
  href: https://artifacts.apis.io/uplead/lifecycle/uplead-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/uplead-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/uplead/changelog/uplead-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/uplead-changelog.yml
- group: operate
  title: UpLead Release Notes
  type: ChangeLog
  url: https://support.uplead.com/en/collections/19646601-release-notes
- group: agent
  href: https://artifacts.apis.io/uplead/llms/uplead-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/uplead-llms.txt
- group: agent
  href: https://artifacts.apis.io/uplead/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.uplead.com/data-api/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.uplead.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.uplead.com/getting-started-with-uplead/
- group: operate
  title: ''
  type: Support
  url: https://support.uplead.com/
- group: start
  title: ''
  type: SignUp
  url: https://app.uplead.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.uplead.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.uplead.com/privacy/
- group: commercial
  href: https://artifacts.apis.io/uplead/terms/uplead-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/uplead-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/uplead/privacy/uplead-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/uplead-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/uplead/eligibility/uplead-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/uplead-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/uplead/ai-preferences/uplead-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/uplead-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/uplead/data-license/uplead-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/uplead-data-license.yml
created: '2026-06-13'
description: UpLead is a B2B contact and company data platform providing a REST API for searching leads, verifying emails, accessing company profiles, and enriching contact information. The API enables developers to look up verified contacts by email or name, search companies by domain or name, run prospector queries to find contacts by job title or function, and perform combined person-plus-company lookups in a single call. UpLead operates on a credit-based billing model where charges only apply when verified data is returned.
examples:
- key_count: 2
  name: Company Search Response
  slug: company-search-response
- key_count: 2
  name: Credits Response
  slug: credits-response
- key_count: 2
  name: Person Search Response
  slug: person-search-response
- key_count: 7
  name: Prospector Search Request
  slug: prospector-search-request
- key_count: 3
  name: Prospector Search Response
  slug: prospector-search-response
finops:
- has_sources: true
  method: derived
  name: UpLead Finops
  primary_unit: account
  service_category: ''
  slug: uplead-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/uplead.png
json_schemas:
- name: UpLead Company
  property_count: 32
  slug: company
- name: UpLead Contact List
  property_count: 3
  slug: list
- name: UpLead Person
  property_count: 20
  slug: person
jsonld:
- class_count: 42
  name: Uplead Context
  property_count: 13
  slug: uplead-context
layout: provider
modified: '2026-08-13'
name: UpLead
nav: Providers
network: true
overview: 'UpLead publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Combined API, Company API, and 5 more. Tagged areas include B2B, Lead Generation, Contact Data, Company Data, and Email Verification.


  The UpLead catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  UpLead''s developer surface includes authentication, documentation, engineering blog, pricing, changelog, API reference, getting-started guide, and 29 more developer resources.'
plans:
- name: UpLead Plans Pricing
  plan_count: 6
  slug: uplead-plans-pricing
- name: UpLead Price Estimates
  plan_count: 0
  slug: uplead-price-estimates
random_paper: 35
rate_limits:
- limit_count: 1
  name: UpLead Rate Limits
  slug: uplead-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: UpLead — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: uplead-jsonschema-spectral-rules
score:
  band: strong
  composite: 55.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.91
  coverage:
    artifact_dirs: 41
    catalog_earned: 74.3
    catalog_earned_first_party: 20.0
    catalog_gap: 40.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 14.4
    contract_quality: 61.6
    developer_ergonomics: 57.6
    discoverability: 66.1
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 55.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/uplead/uplead-2026-06-20T200445.png
security:
- kind: authentication
  name: UpLead Authentication
  slug: uplead-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: UpLead Domain Security
  slug: uplead-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Build and maintain a contact list
  slug: uplead-build-and-maintain-a-contact-list
  url: https://artifacts.apis.io/uplead/skills/uplead-build-and-maintain-a-contact-list.md
- name: Enrich a business email into a contact and company
  slug: uplead-enrich-a-business-email
  url: https://artifacts.apis.io/uplead/skills/uplead-enrich-a-business-email.md
- name: Resolve a company from a name, then enrich it
  slug: uplead-resolve-a-company-from-a-name
  url: https://artifacts.apis.io/uplead/skills/uplead-resolve-a-company-from-a-name.md
- name: Size a prospect segment before paying for it
  slug: uplead-size-then-run-a-prospector-search
  url: https://artifacts.apis.io/uplead/skills/uplead-size-then-run-a-prospector-search.md
slug: uplead
tags:
- B2B
- Lead Generation
- Contact Data
- Company Data
- Email Verification
- Data Enrichment
- Sales Intelligence
website: https://www.uplead.com/
---
