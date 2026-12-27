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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: true
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 58.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Plinth US Grants Data Agentic Access
  operation_count: 40
  slug: plinth-us-grants-data-agentic-access
  summary_line: 40 operations · 12 acting
api_count: 2
apis:
- baseURL: https://data.useplinth.com
  baseurl_source: declared
  description: Plain-English questions answered with SQL the service writes itself. As of 2026-11-08 the developer docs describe plain-English analysis as a site feature (Ask-the-data chat), not a callable endpoint,
  name: Plinth US Grants Data Analyze API
  phrasing_intents:
  - id: askQuestion
    intent: Ask a plain-English question about the grant corpus
    question: Can I ask a plain-English question about the US grant corpus?
  phrasing_ops: 1
  slug: plinth-us-grants-data-analyze-api
- baseURL: https://data.useplinth.com
  baseurl_source: declared
  description: 'The funder-grantee graph: grants, funders, recipients and aggregates.'
  name: Plinth US Grants Data Grants API
  phrasing_intents:
  - id: listGrants
    intent: List individual grants
    question: Which foundations gave grants to a particular nonprofit?
  - id: listFunders
    intent: Rank funders by giving
    question: Which funders gave the most money in a given year?
  - id: listRecipients
    intent: Rank recipients by what they received
    question: Which nonprofits received the most funding from a funder?
  - id: getGrantsSummary
    intent: Summarize grants for a filter
    question: What are the total dollars and grant count for a filter?
  - id: getApiV1GrantsTransactions
    intent: List individual grants (v1)
    question: Can I list every grant row with funder, recipient, amount and purpose?
  - id: getApiV1GrantsFunders
    intent: Rank funders by giving (v1)
    question: Can I rank funders by total dollars received in a year?
  - id: getApiV1GrantsRecipients
    intent: Rank grant recipients by dollars received
    question: Which nonprofits received the most from a philanthropy?
  - id: getApiV1GrantsSummary
    intent: Summarize grants for a filter (v1)
    question: Can I get total dollars, grant count and year-by-year totals for a filter?
  phrasing_ops: 8
  slug: plinth-us-grants-data-grants-api
- baseURL: https://data.useplinth.com
  baseurl_source: declared
  description: Per-organization profiles, financials and IRS compliance facets.
  name: Plinth US Grants Data Organizations API
  phrasing_intents:
  - id: getCompliance
    intent: Screen one organization's IRS status and sanctions
    question: Is this nonprofit exempt under the right IRS subsection and not auto-revoked?
  - id: getEssentials
    intent: Get a nonprofit's core profile
    question: What is the name, location and NTEE classification of a nonprofit?
  - id: getPremier
    intent: Get a nonprofit's full profile
    question: Where does a nonprofit serve and what are its full financials?
  - id: getApiV1ScreeningByEin
    intent: Screen an organization's EIN for IRS status and sanctions
    question: Has the IRS auto-revoked this organization's exemption?
  - id: verifyComplianceReport
    intent: Verify a retained compliance report's signature
    question: Can I confirm a compliance report I kept is authentic?
  - id: getComplianceBulk
    intent: Screen up to 100 nonprofits in one call
    question: Can I screen a batch of nonprofits in a single request?
  - id: getApiV1EssentialsByEin
    intent: Get a nonprofit's core profile
    question: What is the name, location and NTEE classification of a nonprofit?
  - id: searchEssentials
    intent: Search nonprofits by name or keyword
    question: How do I find nonprofits by name or keyword?
  phrasing_ops: 10
  slug: plinth-us-grants-data-organizations-api
- baseURL: https://data.useplinth.com
  baseurl_source: declared
  description: Turn an organization name into an EIN and a canonical URL. No key required.
  name: Plinth US Grants Data Resolve API
  phrasing_intents:
  - id: searchOrganizations
    intent: Resolve a grantee name to an EIN
    question: How do I find the EIN of a nonprofit from its name?
  - id: getApiV1Search
    intent: Resolve an organization name to an EIN and URL
    question: Can I resolve an EIN directly instead of a name?
  phrasing_ops: 2
  slug: plinth-us-grants-data-resolve-api
- baseURL: https://data.useplinth.com
  baseurl_source: declared
  description: Ad-hoc read-only SQL over the warehouse. Paid keys only.
  name: Plinth US Grants Data SQL API
  phrasing_intents:
  - id: runSql
    intent: Run a read-only SQL query over the warehouse
    question: Can I run a raw SQL query against the grants warehouse when the fixed endpoints fall short?
  - id: postApiV1Sql
    intent: Run a read-only SQL query over the warehouse
    question: Can I run a raw SQL query over the warehouse using the v1 endpoint?
  phrasing_ops: 2
  slug: plinth-us-grants-data-sql-api
- baseURL: https://data.useplinth.com
  baseurl_source: declared
  description: Saved grant-monitoring subscriptions (create, update, delete, run on demand) and their run history.
  name: Plinth US Grants Data Pulse API
  phrasing_intents:
  - id: listPulse
    intent: List my monitoring subscriptions
    question: Which organizations am I currently monitoring for changes?
  - id: createPulse
    intent: Start monitoring organizations for changes
    question: How do I watch a nonprofit's filings, grants and people for changes?
  - id: getPulse
    intent: Get one monitoring subscription
    question: What is the latest run summary for one of my subscriptions?
  - id: updatePulse
    intent: Change a monitoring subscription
    question: Can I pause a subscription without deleting it?
  - id: deletePulse
    intent: Delete a monitoring subscription
    question: How do I stop monitoring organizations and delete the subscription?
  - id: runPulse
    intent: Run a subscription now and return the digest
    question: Can I trigger a subscription run right now instead of waiting for its schedule?
  - id: getPulseLatest
    intent: Get the most recent digest of a subscription
    question: What did my subscription find in its most recent run?
  - id: listPulseRuns
    intent: List a subscription's run history
    question: What runs has a subscription run so far?
  phrasing_ops: 9
  slug: plinth-us-grants-data-pulse-api
- baseURL: https://data.useplinth.com
  baseurl_source: declared
  conformant_ops: 0
  description: Bulk lookup of many organizations in one request, with a discoverable list of selectable fields.
  name: Plinth US Grants Data Batch API
  phrasing_intents:
  - id: listBatchFields
    intent: List the fields available for batch lookups
    question: Which fields can I look up for organizations in one batch call?
  - id: batchLookup
    intent: Look up a field across many organizations in one call
    question: How do I get a field value for up to 500 organizations in a single request?
  phrasing_ops: 2
  slug: plinth-us-grants-data-batch-api
- baseURL: https://data.useplinth.com
  baseurl_source: declared
  conformant_ops: 0
  description: Getting a key, including the one an agent can mint for itself.
  name: Plinth US Grants Data Credentials API
  phrasing_intents:
  - id: describeAgentKey
    intent: Read how to mint a trial key
    question: How do I get a trial API key without an account?
  - id: mintAgentKey
    intent: Mint a trial API key
    question: Can I get a free trial key without an account or card?
  - id: takeChallenge
    intent: Take a new challenge on a trial key
    question: Can I get more calls on a trial key after its grant runs out?
  - id: describeChallenge
    intent: Read the challenge loop
    question: How does the trial key challenge loop work?
  - id: answerChallenge
    intent: Answer a trial key challenge
    question: How do I unlock a trial key after answering its questions?
  phrasing_ops: 5
  slug: plinth-us-grants-data-credentials-api
- baseURL: https://data.useplinth.com
  baseurl_source: declared
  conformant_ops: 1
  description: Dataset scope, source freshness, and which Candid parameters this API honors. No key required.
  name: Plinth US Grants Data Meta API
  phrasing_intents:
  - id: getMeta
    intent: Get the dataset scope and freshness
    question: When was the grant corpus last rebuilt?
  phrasing_ops: 1
  slug: plinth-us-grants-data-meta-api
artifact_total: 47
common:
- group: agent
  href: https://artifacts.apis.io/plinth-us-grants-data/agentic-access/plinth-us-grants-data-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/plinth-us-grants-data-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/plinth-us-grants-data/finops/plinth-us-grants-data-finops.yml
  title: ''
  type: FinOps
  url: finops/plinth-us-grants-data-finops.yml
- group: design
  href: https://artifacts.apis.io/plinth-us-grants-data/rules/plinth-us-grants-data-rules.yml
  title: ''
  type: Spectral
  url: rules/plinth-us-grants-data-rules.yml
- group: design
  href: https://artifacts.apis.io/plinth-us-grants-data/json-ld/plinth-us-grants-data-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/plinth-us-grants-data-context.jsonld
- group: operate
  href: https://artifacts.apis.io/plinth-us-grants-data/lifecycle/plinth-us-grants-data-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/plinth-us-grants-data-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/plinth-us-grants-data/hosts/plinth-us-grants-data-hosts.yml
  title: ''
  type: Hosts
  url: hosts/plinth-us-grants-data-hosts.yml
- group: other
  href: https://artifacts.apis.io/plinth-us-grants-data/vendors/plinth-us-grants-data-vendors.yml
  title: ''
  type: Vendors
  url: vendors/plinth-us-grants-data-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.useplinth.com/about/team
- group: other
  href: https://artifacts.apis.io/plinth-us-grants-data/capabilities/plinth-us-grants-data-capability-edges.yml
  title: Plinth US Grants Data Business Capability Map
  type: CapabilityMap
  url: capabilities/plinth-us-grants-data-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/plinth-us-grants-data/rate-limits/plinth-us-grants-data-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/plinth-us-grants-data-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://www.useplinth.com/
- group: agent
  title: ''
  type: MCPServer
  url: https://data.useplinth.com/api/connector/mcp
- group: agent
  href: https://artifacts.apis.io/plinth-us-grants-data/mcp/plinth-us-grants-data-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/plinth-us-grants-data-mcp.yml
- group: other
  href: https://artifacts.apis.io/plinth-us-grants-data/overlays/plinth-us-grants-data-grants-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/plinth-us-grants-data-grants-api-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://data.useplinth.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://data.useplinth.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://data.useplinth.com/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://data.useplinth.com/developers#auth
- group: operate
  title: ''
  type: Support
  url: https://data.useplinth.com/developers#governance
- group: operate
  title: ''
  type: Contact
  url: mailto:data@useplinth.com
- group: commercial
  title: ''
  type: Pricing
  url: https://data.useplinth.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://data.useplinth.com/account
- group: start
  title: ''
  type: Login
  url: https://data.useplinth.com/account
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.useplinth.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.useplinth.com/privacy
- group: auth
  href: https://artifacts.apis.io/plinth-us-grants-data/authentication/plinth-us-grants-data-authentication.yml
  title: ''
  type: Authentication
  url: authentication/plinth-us-grants-data-authentication.yml
- group: auth
  href: https://artifacts.apis.io/plinth-us-grants-data/scopes/plinth-us-grants-data-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/plinth-us-grants-data-scopes.yml
- group: auth
  href: https://artifacts.apis.io/plinth-us-grants-data/security/plinth-us-grants-data-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/plinth-us-grants-data-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/plinth-us-grants-data/security/plinth-us-grants-data-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/plinth-us-grants-data-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/plinth-us-grants-data/security/plinth-us-grants-data-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plinth-us-grants-data-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/plinth-us-grants-data/well-known/plinth-us-grants-data-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/plinth-us-grants-data-well-known.yml
- group: auth
  href: https://artifacts.apis.io/plinth-us-grants-data/well-known/plinth-us-grants-data-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/plinth-us-grants-data-security.txt
- group: other
  href: https://artifacts.apis.io/plinth-us-grants-data/well-known/plinth-us-grants-data-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/plinth-us-grants-data-api-catalog.json
- group: design
  href: https://artifacts.apis.io/plinth-us-grants-data/conformance/plinth-us-grants-data-conformance.yml
  title: ''
  type: Conformance
  url: conformance/plinth-us-grants-data-conformance.yml
- group: design
  href: https://artifacts.apis.io/plinth-us-grants-data/lifecycle/plinth-us-grants-data-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/plinth-us-grants-data-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/plinth-us-grants-data/vocabulary/plinth-us-grants-data-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/plinth-us-grants-data-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/plinth-us-grants-data/plans/plinth-us-grants-data-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/plinth-us-grants-data-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/plinth-us-grants-data/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/plinth-us-grants-data/terms/plinth-us-grants-data-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/plinth-us-grants-data-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/plinth-us-grants-data/privacy/plinth-us-grants-data-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/plinth-us-grants-data-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/plinth-us-grants-data/eligibility/plinth-us-grants-data-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/plinth-us-grants-data-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/plinth-us-grants-data/ai-preferences/plinth-us-grants-data-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/plinth-us-grants-data-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/plinth-us-grants-data/data-license/plinth-us-grants-data-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/plinth-us-grants-data-data-license.yml
created: '2026-08-13'
description: 'A JSON API over the entire US grantmaking universe — about 205,000 grantmaking foundations and 17.9 million grants, read from public IRS Form 990, 990-EZ and 990-PF e-file filings and the IRS Business Master File. The funder-grantee graph traverses in both directions: filter by funder_id for everything a foundation funded, or by recip_id for every funder behind a nonprofit. Offers REST endpoints for grants, organization profiles, an IRS compliance and OFAC screen, an ad-hoc read-only SQL endpoint over a 31-table warehouse, and a hosted OAuth 2.1 MCP connector for AI agents. Entity resolution is free and unmetered. Published by Plinth, trading name of Time to Spare Ltd (UK Companies House 11530023), which also operates plinth.org.uk in the UK.'
finops:
- has_sources: true
  method: derived
  name: Plinth US Grants Data Finops
  primary_unit: subscription
  service_category: ''
  slug: plinth-us-grants-data-finops
  template: false
image: https://data.useplinth.com/plinth-logo.svg
json_schemas:
- name: AgentKeyRequest
  property_count: 3
  slug: plinth-us-grants-data-agent-key-request
- name: AnswerRequest
  property_count: 1
  slug: plinth-us-grants-data-answer-request
- name: BatchRequest
  property_count: 1
  slug: plinth-us-grants-data-batch-request
- name: BatchResponse
  property_count: 6
  slug: plinth-us-grants-data-batch-response
- name: BulkComplianceResponse
  property_count: 8
  slug: plinth-us-grants-data-bulk-compliance-response
- name: ChallengeIssued
  property_count: 5
  slug: plinth-us-grants-data-challenge-issued
- name: ComplianceResponse
  property_count: 8
  slug: plinth-us-grants-data-compliance-response
- name: EssentialsSearchResponse
  property_count: 9
  slug: plinth-us-grants-data-essentials-search-response
- name: EssentialsSearch
  property_count: 7
  slug: plinth-us-grants-data-essentials-search
- name: FundersResponse
  property_count: 9
  slug: plinth-us-grants-data-funders-response
- name: GovFundingResponse
  property_count: 6
  slug: plinth-us-grants-data-gov-funding-response
- name: MetaResponse
  property_count: 8
  slug: plinth-us-grants-data-meta-response
- name: PremierResponse
  property_count: 11
  slug: plinth-us-grants-data-premier-response
- name: PulseCreate
  property_count: 7
  slug: plinth-us-grants-data-pulse-create
- name: PulsePatch
  property_count: 8
  slug: plinth-us-grants-data-pulse-patch
- name: RecipientsResponse
  property_count: 9
  slug: plinth-us-grants-data-recipients-response
- name: SqlResponse
  property_count: 6
  slug: plinth-us-grants-data-sql-response
- name: SummaryResponse
  property_count: 5
  slug: plinth-us-grants-data-summary-response
- name: TransactionsResponse
  property_count: 9
  slug: plinth-us-grants-data-transactions-response
- name: TrialKey
  property_count: 17
  slug: plinth-us-grants-data-trial-key
- name: UnlockResult
  property_count: 6
  slug: plinth-us-grants-data-unlock-result
jsonld:
- class_count: 42
  name: Plinth Us Grants Data Context
  property_count: 135
  slug: plinth-us-grants-data-context
layout: provider
mcp_servers:
- description: ''
  name: Plinth US Grants Data MCP Server
  slug: mcp
modified: '2026-11-08'
name: Plinth US Grants Data
nav: Providers
network: true
overview: 'Plinth US Grants Data publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Analyze API, Grants API, Organizations API, and 6 more. Tagged areas include Philanthropy, Grants, Non-Profit, Foundations, and IRS 990.


  The Plinth US Grants Data catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Plinth US Grants Data''s developer surface includes documentation, API reference, getting-started guide, support, pricing, signup flow, authentication, and 36 more developer resources.'
plans:
- name: Plinth US Grants Data Plans Pricing
  plan_count: 4
  slug: plinth-us-grants-data-plans-pricing
- name: Plinth US Grants Data Price Estimates
  plan_count: 0
  slug: plinth-us-grants-data-price-estimates
random_paper: 7
rate_limits:
- limit_count: 5
  name: Plinth US Grants Data Rate Limits
  slug: plinth-us-grants-data-rate-limits
rules:
- authorship: generated
  effective_rule_count: 117
  extends:
  - spectral:oas
  name: Plinth US Grants Data API Rules
  rule_count: 76
  severity_counts:
    error: 64
    hint: 0
    info: 3
    warn: 9
  slug: plinth-us-grants-data-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Plinth US Grants Data — spectral rules
  rule_count: 10
  severity_counts:
    error: 9
    hint: 0
    info: 0
    warn: 1
  slug: plinth-us-grants-data-spectral
scopes:
- name: Plinth US Grants Data Scopes
  scope_count: 1
  slug: plinth-us-grants-data-scopes
  summary_line: 1 scope
score:
  band: exemplar
  composite: 71.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.04
      facet: regulatory
      mean: 13.3
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.21
  coverage:
    artifact_dirs: 40
    catalog_earned: 93.5
    catalog_earned_first_party: 29.0
    catalog_gap: 21.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 47.0
    contract_quality: 77.6
    developer_ergonomics: 55.2
    discoverability: 93.3
    operational_transparency: 45.2
  previous_composite: 71.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/plinth-us-grants-data/plinth-us-grants-data-2026-08-17T081307.png
security:
- kind: authentication
  name: Plinth US Grants Data Authentication
  slug: plinth-us-grants-data-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Plinth US Grants Data Domain Security
  slug: plinth-us-grants-data-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Plinth US Grants Data Vulnerability Disclosure
  slug: plinth-us-grants-data-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: profile-a-grantmaking-foundation
  slug: plinth-us-grants-data-profile-a-funder
  url: https://artifacts.apis.io/plinth-us-grants-data/skills/plinth-us-grants-data-profile-a-funder.md
- name: query-the-grants-warehouse-with-sql
  slug: plinth-us-grants-data-query-the-warehouse
  url: https://artifacts.apis.io/plinth-us-grants-data/skills/plinth-us-grants-data-query-the-warehouse.md
- name: resolve-an-organization-name-to-an-ein
  slug: plinth-us-grants-data-resolve-an-organization
  url: https://artifacts.apis.io/plinth-us-grants-data/skills/plinth-us-grants-data-resolve-an-organization.md
- name: find-who-funds-a-nonprofit
  slug: plinth-us-grants-data-who-funds-this-nonprofit
  url: https://artifacts.apis.io/plinth-us-grants-data/skills/plinth-us-grants-data-who-funds-this-nonprofit.md
slug: plinth-us-grants-data
tags:
- Philanthropy
- Grants
- Non-Profit
- Foundations
- IRS 990
- Open Data
- Government Spending
- Research
- Agents
- REST
- JSON
- MCP
- SQL
website: https://www.useplinth.com/
---
