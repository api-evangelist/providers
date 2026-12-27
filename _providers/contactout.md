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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.5
  scored_at: '2026-12-26'
api_count: 15
apis:
- baseURL: https://api.contactout.com
  baseurl_source: declared
  description: The API Usage Stats API from ContactOut — 1 operation(s) for api usage stats.
  name: ContactOut API Usage Stats API
  phrasing_intents:
  - id: usageStats
    intent: Get API usage stats
    question: How many API calls have I used this month?
  phrasing_ops: 1
  slug: contactout-api-usage-stats-api
- baseURL: https://api.contactout.com
  baseurl_source: declared
  description: The Campaigns API API from ContactOut — 5 operation(s) for campaigns api.
  name: ContactOut Campaigns API
  phrasing_intents:
  - id: campaignsListCampaigns
    intent: List email campaigns
    question: Which email campaigns have I created?
  - id: campaignsGetCampaign
    intent: Get an email campaign
    question: How do I see the status of one email campaign?
  - id: campaignsAddRecipients
    intent: Add recipients to a campaign
    question: How do I add new contacts to an email campaign?
  - id: campaignsRemoveRecipients
    intent: Remove recipients from a campaign
    question: How do I take contacts off an email campaign?
  - id: campaignsStartCampaign
    intent: Start an email campaign
    question: How do I launch an email campaign?
  - id: campaignsStopCampaign
    intent: Stop an email campaign
    question: How do I pause an email campaign?
  phrasing_ops: 6
  slug: contactout-campaigns-api-api
- baseURL: https://api.contactout.com
  baseurl_source: declared
  description: The Company information from domains API from ContactOut — 1 operation(s) for company information from domains.
  name: ContactOut Company information from domains API
  phrasing_intents:
  - id: companyInformationFromDomains
    intent: Get company information from domains
    question: How do I enrich company profiles from a list of domains?
  phrasing_ops: 1
  slug: contactout-company-information-from-domains-api
- baseURL: https://api.contactout.com
  baseurl_source: declared
  description: The Company Search API API from ContactOut — 1 operation(s) for company search api.
  name: ContactOut Company Search API
  phrasing_intents:
  - id: companySearch
    intent: Find companies using technologies
    question: Which companies use a given technology stack?
  phrasing_ops: 1
  slug: contactout-company-search-api-api
- baseURL: https://api.contactout.com
  baseurl_source: declared
  description: The Contact Checker API API from ContactOut — 3 operation(s) for contact checker api.
  name: ContactOut Contact Checker API
  phrasing_intents:
  - id: contactCheckerPersonalEmailChecker
    intent: Check a person's personal email from LinkedIn
    question: Can I find a person's personal email address from their LinkedIn profile?
  - id: contactCheckerWorkEmailChecker
    intent: Check the work email on a LinkedIn profile
    question: How do I find a person's professional email from their LinkedIn profile?
  - id: contactCheckerPhoneNumberChecker
    intent: Check a person's phone number from LinkedIn
    question: Can I find a person's phone number from their LinkedIn profile?
  phrasing_ops: 3
  slug: contactout-contact-checker-api-api
- baseURL: https://api.contactout.com
  baseurl_source: declared
  description: The Contact Info API - Bulk API from ContactOut — 3 operation(s) for contact info api - bulk.
  name: ContactOut Contact Info API - Bulk API
  phrasing_intents:
  - id: contactInfoBulkV1BulkContactinfo
    intent: Look up contact info for LinkedIn profiles (v1)
    question: Can I get email and phone numbers for a batch of LinkedIn profiles in one v1 request?
  - id: contactInfoBulkV2BulkContactinfo
    intent: Look up contact info for LinkedIn profiles (v2)
    question: Can I get work and personal emails for LinkedIn profiles in one v2 request?
  - id: contactInfoBulkV2BulkContactinfoGet
    intent: Get results of a v2 bulk contact info lookup
    question: How do I retrieve the contact info results once my v2 bulk lookup finishes?
  phrasing_ops: 3
  slug: contactout-contact-info-api-bulk-api
- baseURL: https://api.contactout.com
  baseurl_source: declared
  description: The Contact Info API - Single API from ContactOut — 1 operation(s) for contact info api - single.
  name: ContactOut Contact Info API - Single API
  phrasing_intents:
  - id: contactInfoSingleFromLinkedinProfile
    intent: Find a person's email from their LinkedIn profile
    question: Can I get someone's work email from their LinkedIn profile?
  phrasing_ops: 1
  slug: contactout-contact-info-api-single-api
- baseURL: https://api.contactout.com
  baseurl_source: declared
  description: The Decision Makers API API from ContactOut — 1 operation(s) for decision makers api.
  name: ContactOut Decision Makers API
  phrasing_intents:
  - id: decisionMakers
    intent: Find decision makers at a company
    question: Who are the decision makers at a company?
  phrasing_ops: 1
  slug: contactout-decision-makers-api-api
- baseURL: https://api.contactout.com
  baseurl_source: declared
  description: The Email to LinkedIn API API from ContactOut — 1 operation(s) for email to linkedin api.
  name: ContactOut Email to LinkedIn API
  phrasing_intents:
  - id: emailToLinkedin
    intent: Find a person's LinkedIn profile from an email
    question: How do I find a person's LinkedIn profile from their email address?
  phrasing_ops: 1
  slug: contactout-email-to-linkedin-api-api
- baseURL: https://api.contactout.com
  baseurl_source: declared
  description: The Email Verifier API API from ContactOut — 3 operation(s) for email verifier api.
  name: ContactOut Email Verifier API
  phrasing_intents:
  - id: emailVerifierSingle
    intent: Verify a single email address
    question: Is a given email address valid and deliverable?
  - id: emailVerifierBulk
    intent: Verify many email addresses at once
    question: Can I validate a whole list of email addresses in one request?
  - id: emailVerifierBulkGet
    intent: Check a bulk verification job
    question: Has my bulk email verification finished?
  phrasing_ops: 3
  slug: contactout-email-verifier-api-api
- baseURL: https://api.contactout.com
  baseurl_source: declared
  description: The Hashed Email API API from ContactOut — 1 operation(s) for hashed email api.
  name: ContactOut Hashed Email API
  phrasing_intents:
  - id: hashedEmail
    intent: Look up email addresses from LinkedIn profiles
    question: How do I get email addresses for a list of LinkedIn profiles?
  phrasing_ops: 1
  slug: contactout-hashed-email-api-api
- baseURL: https://api.contactout.com
  baseurl_source: declared
  description: The LinkedIn Profile API API from ContactOut — 2 operation(s) for linkedin profile api.
  name: ContactOut LinkedIn Profile API
  phrasing_intents:
  - id: linkedinProfileFromLinkedinUrl
    intent: Find a person's email and phone from a LinkedIn profile
    question: How do I get a person's email and phone number from their LinkedIn profile URL?
  - id: linkedinProfileFromEmailAddress
    intent: Find a person's LinkedIn profile from an email address
    question: How do I find a person's LinkedIn profile from their email address?
  phrasing_ops: 2
  slug: contactout-linkedin-profile-api-api
- baseURL: https://api.contactout.com
  baseurl_source: declared
  description: The People Count API API from ContactOut — 1 operation(s) for people count api.
  name: ContactOut People Count API
  phrasing_intents:
  - id: peopleCount
    intent: Count people records
    question: How many people records does ContactOut hold?
  phrasing_ops: 1
  slug: contactout-people-count-api-api
- baseURL: https://api.contactout.com
  baseurl_source: declared
  description: The People Enrich API API from ContactOut — 1 operation(s) for people enrich api.
  name: ContactOut People Enrich API
  phrasing_intents:
  - id: peopleEnrich
    intent: Find a person's email and phone
    question: How do I get a person's work email and phone from their LinkedIn?
  phrasing_ops: 1
  slug: contactout-people-enrich-api-api
- baseURL: https://api.contactout.com
  baseurl_source: declared
  description: The People Search API API from ContactOut — 1 operation(s) for people search api.
  name: ContactOut People Search API
  phrasing_intents:
  - id: peopleSearch
    intent: Find people by job title, skills and company
    question: How do I find people with a given job title and skills at a company?
  phrasing_ops: 1
  slug: contactout-people-search-api-api
artifact_total: 57
asyncapis:
- description: ''
  name: Contactout Webhooks
  slug: contactout-webhooks
common:
- group: design
  href: https://artifacts.apis.io/contactout/json-ld/contactout-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/contactout-context.jsonld
- group: design
  href: https://artifacts.apis.io/contactout/vocabulary/contactout-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/contactout-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/contactout/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/contactout/asyncapi/contactout-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/contactout-webhooks.yml
- group: design
  href: https://artifacts.apis.io/contactout/data-model/contactout-data-model.yml
  title: ''
  type: DataModel
  url: data-model/contactout-data-model.yml
- group: design
  href: https://artifacts.apis.io/contactout/conventions/contactout-conventions.yml
  title: ''
  type: Conventions
  url: conventions/contactout-conventions.yml
- group: other
  href: https://artifacts.apis.io/contactout/overlays/contactout-openapi-generated-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/contactout-openapi-generated-overlay.yaml
- group: build
  href: https://artifacts.apis.io/contactout/mcp/contactout-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/contactout-tool-crosswalk.yml
- group: operate
  href: https://artifacts.apis.io/contactout/rate-limits/contactout-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/contactout-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/contactout/plans/contactout-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/contactout-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/contactout/rules/contactout-rules.yml
  title: ''
  type: Spectral
  url: rules/contactout-rules.yml
- group: auth
  href: https://artifacts.apis.io/contactout/authentication/contactout-authentication.yml
  title: ''
  type: Authentication
  url: authentication/contactout-authentication.yml
- group: auth
  href: https://artifacts.apis.io/contactout/scopes/contactout-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/contactout-scopes.yml
- group: design
  href: https://artifacts.apis.io/contactout/lifecycle/contactout-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/contactout-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/contactout/errors/contactout-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/contactout-problem-types.yml
- group: design
  href: https://artifacts.apis.io/contactout/conformance/contactout-conformance.yml
  title: ''
  type: Conformance
  url: conformance/contactout-conformance.yml
- group: agent
  href: https://artifacts.apis.io/contactout/llms/contactout-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/contactout-llms.txt
- group: agent
  href: https://artifacts.apis.io/contactout/mcp/contactout-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/contactout-mcp.yml
- group: agent
  href: https://artifacts.apis.io/contactout/well-known/contactout-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/contactout-well-known.yml
- group: other
  href: https://artifacts.apis.io/contactout/hosts/contactout-hosts.yml
  title: ''
  type: Hosts
  url: hosts/contactout-hosts.yml
- group: other
  href: https://artifacts.apis.io/contactout/vendors/contactout-vendors.yml
  title: ''
  type: Vendors
  url: vendors/contactout-vendors.yml
- group: build
  href: https://artifacts.apis.io/contactout/packages/contactout-packages.yml
  title: ''
  type: SDKs
  url: packages/contactout-packages.yml
- group: build
  href: https://artifacts.apis.io/contactout/packages/contactout-packages.yml
  title: ''
  type: Packages
  url: packages/contactout-packages.yml
- group: auth
  href: https://artifacts.apis.io/contactout/security/contactout-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/contactout-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://contactout.com
- group: docs
  title: ''
  type: Documentation
  url: https://api.contactout.com
- group: docs
  title: ''
  type: APIReference
  url: https://api.contactout.com
- group: company
  title: ''
  type: Blog
  url: https://blog.contactout.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.contactout.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://contactout.com/pricing
- group: start
  title: ''
  type: Login
  url: https://contactout.com/login
- group: start
  title: ''
  type: SignUp
  url: https://contactout.com/register?from=home
- group: commercial
  title: ''
  type: TermsOfService
  url: https://contactout.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://contactout.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/contactout
- group: operate
  title: ''
  type: HelpCenter
  url: https://contactout.freshdesk.com/support/home
- group: agent
  title: ''
  type: LLMsTxt
  url: https://contactout.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/contactout/terms/contactout-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/contactout-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/contactout/privacy/contactout-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/contactout-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/contactout/eligibility/contactout-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/contactout-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/contactout/ai-preferences/contactout-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/contactout-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/contactout/data-license/contactout-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/contactout-data-license.yml
created: '2026-10-07'
description: ContactOut is a B2B email finder and professional contact data platform (ContactOut Pty Ltd, founded 2015, San Francisco) that provides verified personal and work emails, phone numbers and enriched people and company profiles for 350M professionals across 40M companies, delivered through a Chrome extension, search portal, bulk tools, a REST API at api.contactout.com and a hosted MCP server at contactout.com/mcp. Used by recruiters and sales teams; GDPR and CCPA compliant with a published opt-out, and intended for professional B2B use only.
finops:
- has_sources: true
  method: derived
  name: ContactOut Finops
  primary_unit: subscription
  service_category: ''
  slug: contactout-finops
  template: false
image: https://contactout.com/images/logo-square-200px.png
json_schemas:
- name: CampaignsAddRecipientsRequest
  property_count: 1
  slug: contactout-campaigns-add-recipients-request
- name: CampaignsAddRecipientsResponse
  property_count: 6
  slug: contactout-campaigns-add-recipients-response
- name: CampaignsListCampaignsResponse
  property_count: 6
  slug: contactout-campaigns-list-campaigns-response
- name: CampaignsRemoveRecipientsRequest
  property_count: 1
  slug: contactout-campaigns-remove-recipients-request
- name: CampaignsStartCampaignResponse
  property_count: 5
  slug: contactout-campaigns-start-campaign-response
- name: CompanyInformationFromDomainsResponse
  property_count: 2
  slug: contactout-company-information-from-domains-response
- name: CompanySearchRequest
  property_count: 12
  slug: contactout-company-search-request
- name: ContactCheckerPersonalEmailCheckerResponse
  property_count: 2
  slug: contactout-contact-checker-personal-email-checker-response
- name: ContactCheckerPhoneNumberCheckerResponse
  property_count: 2
  slug: contactout-contact-checker-phone-number-checker-response
- name: ContactCheckerWorkEmailCheckerResponse
  property_count: 2
  slug: contactout-contact-checker-work-email-checker-response
- name: ContactInfoBulkV1BulkContactinfoRequest
  property_count: 3
  slug: contactout-contact-info-bulk-v1-bulk-contactinfo-request
- name: ContactInfoBulkV1BulkContactinfoResponse
  property_count: 2
  slug: contactout-contact-info-bulk-v1-bulk-contactinfo-response
- name: ContactInfoBulkV2BulkContactinfoGetResponse
  property_count: 3
  slug: contactout-contact-info-bulk-v2-bulk-contactinfo-get-response
- name: ContactInfoBulkV2BulkContactinfoRequest
  property_count: 4
  slug: contactout-contact-info-bulk-v2-bulk-contactinfo-request
- name: ContactInfoBulkV2BulkContactinfoResponse
  property_count: 2
  slug: contactout-contact-info-bulk-v2-bulk-contactinfo-response
- name: ContactInfoSingleFromLinkedinProfileResponse
  property_count: 2
  slug: contactout-contact-info-single-from-linkedin-profile-response
- name: DecisionMakersResponse
  property_count: 2
  slug: contactout-decision-makers-response
- name: EmailToLinkedinResponse
  property_count: 2
  slug: contactout-email-to-linkedin-response
- name: EmailVerifierBulkRequest
  property_count: 2
  slug: contactout-email-verifier-bulk-request
- name: EmailVerifierBulkResponse
  property_count: 3
  slug: contactout-email-verifier-bulk-response
- name: HashedEmailRequest
  property_count: 1
  slug: contactout-hashed-email-request
- name: HashedEmailResponse
  property_count: 6
  slug: contactout-hashed-email-response
- name: LinkedinProfileFromEmailAddressResponse
  property_count: 2
  slug: contactout-linkedin-profile-from-email-address-response
- name: LinkedinProfileFromLinkedinUrlResponse
  property_count: 2
  slug: contactout-linkedin-profile-from-linkedin-url-response
- name: PeopleCountResponse
  property_count: 5
  slug: contactout-people-count-response
- name: PeopleEnrichResponse
  property_count: 2
  slug: contactout-people-enrich-response
- name: PeopleSearchRequest
  property_count: 37
  slug: contactout-people-search-request
jsonld:
- class_count: 31
  name: Contactout Context
  property_count: 87
  slug: contactout-context
layout: provider
mcp_servers:
- description: ContactOut provides an MCP (Model Context Protocol) server that lets AI assistants like Claude, Cursor, and other MCP-compatible clients call ContactOut APIs directly. Use natural language to find con
  name: ContactOut MCP
  slug: contactout-mcp
modified: '2026-10-07'
name: ContactOut
nav: Providers
network: true
overview: 'ContactOut is listed with 15 APIs on the [APIs.io](https://apis.io/) network, including API Usage Stats API, Campaigns API, Company information from domains API, and 12 more. Tagged areas include Company, Contact Data, Email Finder, Data Enrichment, and People Search.


  The ContactOut catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  ContactOut''s developer surface includes authentication, documentation, API reference, engineering blog, pricing, signup flow, and 36 more developer resources.'
plans:
- name: ContactOut Plans Pricing
  plan_count: 4
  slug: contactout-plans-pricing
- name: ContactOut Price Estimates
  plan_count: 0
  slug: contactout-price-estimates
random_paper: 12
rate_limits:
- limit_count: 3
  name: ContactOut Rate Limits
  slug: contactout-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: ContactOut API Rules
  rule_count: 16
  severity_counts:
    error: 15
    hint: 0
    info: 1
    warn: 0
  slug: contactout-rules
scopes:
- name: ContactOut Scopes
  scope_count: 1
  slug: contactout-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 53.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.64
  coverage:
    artifact_dirs: 40
    catalog_earned: 92.0
    catalog_earned_first_party: 24.0
    catalog_gap: 23.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 19.7
    contract_quality: 37.1
    developer_ergonomics: 43.6
    discoverability: 80.0
    operational_transparency: 54.8
  previous_composite: 53.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 16
      marker_coverage: 100.0
      total: 16
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/contactout/contactout-2026-10-11T103232.png
security:
- kind: authentication
  name: ContactOut Authentication
  slug: contactout-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ContactOut Domain Security
  slug: contactout-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: contactout-find-contact-from-linkedin
  slug: contactout-find-contact-from-linkedin
  url: https://artifacts.apis.io/contactout/skills/contactout-find-contact-from-linkedin.md
- name: contactout-prospect-search
  slug: contactout-prospect-search
  url: https://artifacts.apis.io/contactout/skills/contactout-prospect-search.md
- name: contactout-run-campaign
  slug: contactout-run-campaign
  url: https://artifacts.apis.io/contactout/skills/contactout-run-campaign.md
- name: contactout-verify-emails
  slug: contactout-verify-emails
  url: https://artifacts.apis.io/contactout/skills/contactout-verify-emails.md
slug: contactout
tags:
- Company
- Contact Data
- Email Finder
- Data Enrichment
- People Search
- Company Search
- Email Verification
- Sales Intelligence
- Recruiting
- B2B Data
website: https://contactout.com
---
