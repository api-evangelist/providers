---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: Enrich Agentic Access
  operation_count: 64
  slug: enrich-so-agentic-access
  summary_line: 64 operations · 17 acting
api_count: 7
apis:
- baseURL: https://dev.enrich.so/api/v3
  baseurl_source: declared
  description: Find a professional email from a first name, last name and company domain, single or in batches of up to 500,000 leads.
  name: Enrich Email Finder API
  phrasing_intents:
  - id: findProfessionalEmail
    intent: Find a professional email from a name and domain
    question: How do I find a person's work email from their first name, last name and company domain?
  - id: findEmailsBatch
    intent: Submit a batch of names and domains to find emails
    question: Can I find professional emails for many people in one request?
  - id: getEmailFinderBatchStatus
    intent: Check a batch email lookup's progress
    question: Has my batch of email lookups finished yet?
  - id: getEmailFinderBatchResults
    intent: Get the results of a finished email batch
    question: Where do I get the emails found in my batch?
  phrasing_ops: 4
  slug: enrich-so-email-finder-api
- baseURL: https://dev.enrich.so/api/v3
  baseurl_source: declared
  description: Search, count, reveal, enrich, unlock and export leads across people and organizations, with saved searches and asynchronous reveal and export jobs.
  name: Enrich Lead Finder API
  phrasing_intents:
  - id: searchLeads
    intent: Search people, companies and insights
    question: How do I find people and companies matching a set of filters?
  - id: countMatchingLeads
    intent: Count leads matching filters
    question: How many leads match my filters without returning records?
  - id: revealContactInfo
    intent: Reveal email and phone for leads
    question: How do I get the email address of a lead I found?
  - id: enrichLeads
    intent: Enrich leads with email or phone
    question: What does it cost to enrich a lead with a phone number compared to an email?
  - id: exportLeads
    intent: Export leads to CSV
    question: How do I export leads to a CSV file with their email addresses?
  - id: listExportJobs
    intent: List lead export jobs
    question: Which CSV exports have I run recently?
  - id: getExportJob
    intent: Check a lead export job
    question: Has my lead export finished yet?
  - id: downloadExportJob
    intent: Download a lead export CSV
    question: Where do I download the CSV file from a completed lead export?
  phrasing_ops: 16
  slug: enrich-so-lead-finder-api
- baseURL: https://dev.enrich.so/api/v3
  baseurl_source: declared
  description: Find phone and mobile numbers for a person from an email address or profile URL, single or in bulk.
  name: Enrich Phone Finder API
  phrasing_intents:
  - id: findPhoneNumbers
    intent: Find phone numbers for a person
    question: Can I get a person's phone number from their email address?
  - id: findPhoneNumbersBatch
    intent: Submit people for phone lookup in bulk
    question: Can I submit a batch of people to find their phone numbers asynchronously?
  - id: createPhoneBulkJob
    intent: Submit a large batch of people for phone lookup
    question: Can I submit up to 500,000 emails or profile URLs for phone lookup?
  - id: getPhoneBulkJobStatus
    intent: Check a bulk phone lookup job's progress
    question: How far along is my bulk phone lookup job?
  - id: getPhoneBulkJobResults
    intent: Get results of a bulk phone lookup
    question: Which people actually had phone numbers found in my bulk lookup?
  phrasing_ops: 5
  slug: enrich-so-phone-finder-api
- baseURL: https://dev.enrich.so/api/v3
  baseurl_source: declared
  description: List team members and manage pending team invitations for the organization behind the API key.
  name: Enrich Teams API
  phrasing_intents:
  - id: inviteTeamMember
    intent: Invite someone to a team
    question: How do I invite a colleague to join my team?
  - id: listTeamInvitations
    intent: List pending team invitations
    question: Who has been invited to my team but hasn't accepted yet?
  - id: cancelInvitation
    intent: Cancel a pending team invitation
    question: Can I withdraw an invitation before the person accepts?
  - id: listTeamMembers
    intent: List everyone in a team
    question: Who are the members of my team and what roles do they hold?
  phrasing_ops: 4
  slug: enrich-so-teams-api
- baseURL: https://dev.enrich.so/api/v3
  baseurl_source: declared
  description: Find employees at a company and run cascading ICP (ideal customer profile) people searches.
  name: Enrich People Search API
  phrasing_intents:
  - id: employeeFinder
    intent: Find employees at a company
    question: How do I find the people at a company from its LinkedIn URL?
  - id: waterfallIcpSearch
    intent: Search people with cascading ICP filters
    question: How do I find people at a company using a cascading ICP filter?
  phrasing_ops: 2
  slug: enrich-so-people-search-api
- baseURL: https://api.enrich.so
  baseurl_source: contract
  description: The Authentication API from Enrich — 1 operation(s) for authentication.
  name: Enrich Authentication API
  phrasing_intents:
  - id: getV1ApiAuth
    intent: Get an API authentication token
    question: How do I get an API key to call Enrich Labs services?
  phrasing_ops: 1
  slug: enrich-so-authentication-api
- baseURL: https://dev.enrich.so/api/v3
  baseurl_source: declared
  description: The Company Followers API from Enrich — 7 operation(s) for company followers.
  name: Enrich Company Followers API
  phrasing_intents:
  - id: continueCompanyFollowerScrape
    intent: Continue a partial company follower scrape
    question: How do I fill the gap in a company follower scrape that under-delivered?
  - id: checkCompanyFollowerLimit
    intent: Check the company follower scraping limit
    question: What is my team's daily company follower scraping limit?
  - id: exportCompanyFollowerCsv
    intent: Export company follower results as CSV
    question: How do I download the scraped company follower profiles as a CSV?
  - id: getCompanyFollowerProgress
    intent: Check a company follower scrape's progress
    question: Is my company follower data scrape finished?
  - id: getCompanyFollowerResults
    intent: Get company follower profiles for a batch
    question: What company follower profiles were found in my completed batch?
  phrasing_ops: 5
  slug: enrich-so-company-followers-api
- baseURL: https://dev.enrich.so/api/v3
  baseurl_source: declared
  description: The Company Followers/Count Estimation API from Enrich — 2 operation(s) for company followers/count estimation.
  name: Enrich Company Followers/Count Estimation API
  phrasing_intents:
  - id: startCountEstimate
    intent: Estimate a company's followers by filters
    question: How many people at a company match certain job titles or seniority?
  - id: getCountEstimateStatus
    intent: Get a follower count estimation result
    question: Is my follower count estimation finished?
  phrasing_ops: 2
  slug: enrich-so-company-followers-count-estimation-api
- baseURL: https://dev.enrich.so/api/v3
  baseurl_source: declared
  description: The Email Validation API from Enrich — 4 operation(s) for email validation.
  name: Enrich Email Validation API
  phrasing_intents:
  - id: validateEmail
    intent: Check whether an email is deliverable
    question: Is a given email address deliverable?
  - id: batchValidateEmails
    intent: Validate a batch of emails
    question: How do I validate up to half a million emails in one request?
  - id: getEmailValidationBatchStatus
    intent: Check a batch validation's progress
    question: Has my batch of email validations finished yet?
  - id: getEmailValidationBatchResults
    intent: Get the results of an email validation batch
    question: Where do I get the deliverability results for a batch of emails?
  phrasing_ops: 4
  slug: enrich-so-email-validation-api
- baseURL: https://api.enrich.so
  baseurl_source: contract
  description: The Enrich API from Enrich — 1 operation(s) for enrich.
  name: Enrich API
  phrasing_intents:
  - id: getV2ApiPerson
    intent: Enrich a person by email
    question: Can I enrich a person's profile from just their email address?
  phrasing_ops: 1
  slug: enrich-so-enrich-api
- baseURL: https://dev.enrich.so/api/v3
  baseurl_source: declared
  description: The IP to Company API from Enrich — 4 operation(s) for ip to company.
  name: Enrich IP to Company API
  phrasing_intents:
  - id: ipToCompany
    intent: Resolve a company from an IP address
    question: Which company owns a given IP address?
  - id: batchIpToCompany
    intent: Look up many IPs in one batch
    question: How do I resolve company and geolocation for thousands of IPs at once?
  - id: getIpToCompanyBatchStatus
    intent: Check a batch lookup's progress
    question: Has my IP batch lookup finished yet?
  - id: getIpToCompanyBatchResults
    intent: Get results of a finished IP batch
    question: Where do I download the company results from a finished batch?
  phrasing_ops: 4
  slug: enrich-so-ip-to-company-api
- baseURL: https://dev.enrich.so/api/v3
  baseurl_source: declared
  description: The Reverse Email Lookup API from Enrich — 4 operation(s) for reverse email lookup.
  name: Enrich Reverse Email Lookup API
  phrasing_intents:
  - id: bulkReverseLookup
    intent: Look up many emails in one batch
    question: How do I enrich a whole list of email addresses at once?
  - id: getBulkLookupStatus
    intent: Check a bulk lookup's progress
    question: Has my bulk email lookup finished yet?
  - id: getBulkLookupResults
    intent: Get the results of a bulk lookup
    question: Where do I get the professional profiles from a bulk lookup?
  - id: reverseLookup
    intent: Look up one professional profile by email
    question: How do I find a person's professional profile from their email?
  phrasing_ops: 4
  slug: enrich-so-reverse-email-lookup-api
- baseURL: https://dev.enrich.so/api/v3
  baseurl_source: declared
  description: The Wallets API from Enrich — 2 operation(s) for wallets.
  name: Enrich Wallets API
  phrasing_intents:
  - id: getWalletBalance
    intent: Check my credit balance
    question: How many credits are left on my Enrich credit wallet?
  - id: getWalletTransactions
    intent: List credit wallet transactions
    question: What has been deducted from my credit wallet recently?
  phrasing_ops: 2
  slug: enrich-so-wallets-api
- baseURL: https://dev.enrich.so/api/v3
  baseurl_source: declared
  description: Credit balance and transaction history.
  name: Enrich Account API
  phrasing_intents:
  - id: getCreditBalance
    intent: Check my prepaid credit balance
    question: How many prepaid credits do I have left?
  - id: getTransactionHistory
    intent: List credit transaction history
    question: What credit transactions have been charged or refunded against my account?
  phrasing_ops: 2
  slug: enrich-so-account-api
- baseURL: https://dev.enrich.so/api/v3
  baseurl_source: declared
  description: IP-to-company resolution and LinkedIn company-follower scraping.
  name: Enrich Company Intelligence API
  phrasing_intents:
  - id: resolveCompanyFromIp
    intent: Resolve a company from an IP address
    question: Which company and country owns a given IP address?
  - id: startCompanyFollowerScrape
    intent: Scrape a company's LinkedIn followers
    question: How do I pull the LinkedIn followers of a company page?
  - id: getCompanyFollowerResults
    intent: Get a company follower scrape's results
    question: Where do I fetch the profiles scraped from a company's followers?
  phrasing_ops: 3
  slug: enrich-so-company-intelligence-api
- baseURL: https://dev.enrich.so/api/v3
  baseurl_source: declared
  description: Validate email addresses for deliverability.
  name: Enrich Email Verification API
  phrasing_intents:
  - id: validateEmail
    intent: Check whether an email is deliverable
    question: Is a given email address valid and deliverable?
  - id: validateEmailsBatch
    intent: Validate up to 500,000 emails in one batch
    question: Can I validate a large list of emails at once?
  phrasing_ops: 2
  slug: enrich-so-email-verification-api
- baseURL: https://dev.enrich.so/api/v3
  baseurl_source: declared
  description: Reverse email lookup returning a person's professional profile.
  name: Enrich Person Enrichment API
  phrasing_intents:
  - id: lookupProfileByEmail
    intent: Look up a professional profile by email
    question: Can I get a person's headline, company and skills from just their email?
  - id: lookupProfilesBatch
    intent: Look up many profiles in a batch
    question: Can I submit a list of emails for enrichment in one request?
  - id: getBulkLookupResults
    intent: Check a bulk lookup batch
    question: Has my batch of email lookups finished?
  phrasing_ops: 3
  slug: enrich-so-person-enrichment-api
- baseURL: https://dev.enrich.so/api/v3
  baseurl_source: declared
  description: The Webhooks API from Enrich — 0 operation(s) for webhooks.
  name: Enrich Webhooks API
  slug: enrich-so-webhooks-api
artifact_total: 43
asyncapis:
- description: ''
  name: Enrich So Webhooks
  slug: enrich-so-webhooks
collections:
- collection_type: open
  name: Enrich Account API
  slug: open-enrich-so-account-api
- collection_type: open
  name: Enrich Company Intelligence API
  slug: open-enrich-so-company-intelligence-api
- collection_type: open
  name: Enrich Email Finder API
  slug: open-enrich-so-email-finder-api
- collection_type: open
  name: Enrich Email Verification API
  slug: open-enrich-so-email-verification-api
- collection_type: open
  name: Enrich Lead Finder API
  slug: open-enrich-so-lead-finder-api
- collection_type: open
  name: Enrich People Search API
  slug: open-enrich-so-people-search-api
- collection_type: open
  name: Enrich Person Enrichment API
  slug: open-enrich-so-person-enrichment-api
- collection_type: open
  name: Enrich Phone Finder API
  slug: open-enrich-so-phone-finder-api
- collection_type: open
  name: Enrich Teams API
  slug: open-enrich-so-teams-api
- collection_type: open
  name: Enrich API
  slug: open-enrich-so
common:
- group: other
  href: https://artifacts.apis.io/enrich-so/capabilities/enrich-so-capability-edges.yml
  title: Enrich Business Capability Map
  type: CapabilityMap
  url: capabilities/enrich-so-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/enrich-so/overlays/enrich-so-account-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/enrich-so-account-overlay.yaml
- group: other
  href: https://artifacts.apis.io/enrich-so/overlays/enrich-so-company-intelligence-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/enrich-so-company-intelligence-overlay.yaml
- group: other
  href: https://artifacts.apis.io/enrich-so/overlays/enrich-so-email-verification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/enrich-so-email-verification-overlay.yaml
- group: other
  href: https://artifacts.apis.io/enrich-so/overlays/enrich-so-person-enrichment-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/enrich-so-person-enrichment-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/enrich-so/security/enrich-so-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enrich-so-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/enrich-so/agentic-access/enrich-so-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/enrich-so-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/enrich-so/authentication/enrich-so-authentication.yml
  title: ''
  type: Authentication
  url: authentication/enrich-so-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/enrich-so
- group: company
  title: ''
  type: Website
  url: https://www.enrich.so
- group: docs
  title: ''
  type: Documentation
  url: https://doc.enrich.so/introduction-1951028m0
- group: commercial
  href: https://artifacts.apis.io/enrich-so/plans/enrich-so-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/enrich-so-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/enrich-so/rate-limits/enrich-so-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/enrich-so-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/enrich-so/finops/enrich-so-finops.yml
  title: ''
  type: FinOps
  url: finops/enrich-so-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.enrich.so/blog
- group: build
  href: https://artifacts.apis.io/enrich-so/packages/enrich-so-packages.yml
  title: ''
  type: Packages
  url: packages/enrich-so-packages.yml
- group: build
  href: https://artifacts.apis.io/enrich-so/packages/enrich-so-packages.yml
  title: ''
  type: SDKs
  url: packages/enrich-so-packages.yml
- group: agent
  href: https://artifacts.apis.io/enrich-so/well-known/enrich-so-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/enrich-so-well-known.yml
- group: agent
  href: https://artifacts.apis.io/enrich-so/mcp/enrich-so-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/enrich-so-mcp.yml
- group: build
  href: https://artifacts.apis.io/enrich-so/mcp/enrich-so-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/enrich-so-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/enrich-so/llms/enrich-so-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/enrich-so-llms.txt
- group: design
  href: https://artifacts.apis.io/enrich-so/conformance/enrich-so-conformance.yml
  title: ''
  type: Conformance
  url: conformance/enrich-so-conformance.yml
- group: design
  href: https://artifacts.apis.io/enrich-so/errors/enrich-so-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/enrich-so-problem-types.yml
- group: design
  href: https://artifacts.apis.io/enrich-so/lifecycle/enrich-so-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/enrich-so-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.enrich.so
- group: auth
  href: https://artifacts.apis.io/enrich-so/scopes/enrich-so-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/enrich-so-scopes.yml
- group: design
  href: https://artifacts.apis.io/enrich-so/conventions/enrich-so-conventions.yml
  title: ''
  type: Conventions
  url: conventions/enrich-so-conventions.yml
- group: operate
  href: https://artifacts.apis.io/enrich-so/changelog/enrich-so-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/enrich-so-changelog.yml
- group: design
  href: https://artifacts.apis.io/enrich-so/data-model/enrich-so-data-model.yml
  title: ''
  type: DataModel
  url: data-model/enrich-so-data-model.yml
- group: design
  href: https://artifacts.apis.io/enrich-so/asyncapi/enrich-so-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/enrich-so-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/enrich-so/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  title: ''
  type: APIReference
  url: https://doc.enrich.so/api-reference-1951025m0
- group: start
  title: ''
  type: DeveloperPortal
  url: https://doc.enrich.so/introduction-1951028m0
- group: start
  title: ''
  type: GettingStarted
  url: https://doc.enrich.so/quickstart-1951029m0
- group: commercial
  title: ''
  type: Pricing
  url: https://doc.enrich.so/credits-pricing-1951027m0
- group: start
  title: ''
  type: SignUp
  url: https://dash.enrich.so
- group: start
  title: ''
  type: Login
  url: https://dash.enrich.so/dashboard/api-keys
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.enrich.so/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.enrich.so/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/maximiseai
- group: build
  href: https://artifacts.apis.io/enrich-so/collections/enrich-so.postman_collection.json
  title: ''
  type: PostmanCollection
  url: collections/enrich-so.postman_collection.json
- group: build
  href: https://artifacts.apis.io/enrich-so/collections/enrich-so.opencollection.json
  title: ''
  type: OpenCollection
  url: collections/enrich-so.opencollection.json
- group: commercial
  href: https://artifacts.apis.io/enrich-so/terms/enrich-so-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/enrich-so-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/enrich-so/privacy/enrich-so-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/enrich-so-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/enrich-so/eligibility/enrich-so-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/enrich-so-eligibility.yml
created: '2026-07-11'
description: Enrich (enrich.so), operated by Enrich Labs, is a person and company data enrichment API for B2B go-to-market, sales, and web intelligence teams. From a single REST interface at https://dev.enrich.so/api/v3 it resolves a professional profile from an email address (reverse email lookup), finds and verifies professional email addresses, finds mobile and phone numbers, resolves a company and geolocation from an IP address, searches a lead-finder database of people and organizations, finds employees at a company, and scrapes LinkedIn company followers. Fifty-one operations across nine products, every one of them metered against a single prepaid credit balance and refunded when a lookup finds nothing. Every bulk product follows one submit/poll/results shape with reserve-and-settle billing, ten typed webhook callbacks, RFC 9457 problem details on every error, and official TypeScript and Go SDKs. Enrich also operates a first-party remote MCP server at mcp.enrich.so with OAuth 2.0 and
  dynamic client registration.
finops:
- has_sources: true
  method: searched
  name: Enrich Finops
  primary_unit: ''
  service_category: Data Enrichment and Intelligence
  slug: enrich-so-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/enrich-so.png
layout: provider
mcp_servers:
- description: 'Enrich operates a first-party REMOTE MCP server at https://mcp.enrich.so/mcp. It is a Streamable-HTTP MCP endpoint (Express, CORS-open, mcp-session-id exposed) that an MCP client can POST to directly '
  name: Enrich MCP Server
  slug: enrich-so-mcp-yml
modified: '2026-09-16'
name: Enrich
nav: Providers
network: true
overview: 'Enrich publishes 7 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Email Finder API, Lead Finder API, Phone Finder API, and 15 more. Tagged areas include Data Enrichment, Contact Discovery, Web Intelligence, B2B Data, and Lead Enrichment.


  The Enrich catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Enrich''s developer surface includes authentication, documentation, engineering blog, changelog, API reference, getting-started guide, pricing, and 38 more developer resources.'
plans:
- name: Enrich Plans Pricing
  plan_count: 3
  slug: enrich-so-plans-pricing
- name: Enrich Price Estimates
  plan_count: 0
  slug: enrich-so-price-estimates
random_paper: 24
rate_limits:
- limit_count: 18
  name: Enrich Rate Limits
  slug: enrich-so-rate-limits
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: Enrich API Rules
  rule_count: 71
  severity_counts:
    error: 53
    hint: 0
    info: 6
    warn: 12
  slug: enrich-so-rules
scopes:
- name: Enrich Scopes
  scope_count: 1
  slug: enrich-so-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 62.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.31
  coverage:
    artifact_dirs: 38
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 31.8
    contract_quality: 62.9
    developer_ergonomics: 61.0
    discoverability: 80.0
    operational_transparency: 69.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 62.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/enrich-so/enrich-so-2026-07-25T213424.png
security:
- kind: authentication
  name: Enrich Authentication
  slug: enrich-so-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Enrich Domain Security
  slug: enrich-so-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: build-a-lead-list-without-overspending
  slug: build-a-lead-list-without-overspending
  url: https://artifacts.apis.io/enrich-so/skills/build-a-lead-list-without-overspending.md
- name: enrich-a-person-from-an-email
  slug: enrich-a-person-from-an-email
  url: https://artifacts.apis.io/enrich-so/skills/enrich-a-person-from-an-email.md
- name: find-and-verify-a-work-email
  slug: find-and-verify-a-work-email
  url: https://artifacts.apis.io/enrich-so/skills/find-and-verify-a-work-email.md
- name: run-a-bulk-enrichment-job
  slug: run-a-bulk-enrichment-job
  url: https://artifacts.apis.io/enrich-so/skills/run-a-bulk-enrichment-job.md
slug: enrich-so
tags:
- Data Enrichment
- Contact Discovery
- Web Intelligence
- B2B Data
- Lead Enrichment
- Email Finder
- Email Verification
- Phone Numbers
- People Search
- IP Intelligence
- LinkedIn
- Reference Data
- MCP
website: https://www.enrich.so
---
