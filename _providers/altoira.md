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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 40.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: AltoIRA Agentic Access
  operation_count: 17
  slug: altoira-agentic-access
  summary_line: 17 operations · 11 acting
api_count: 1
apis:
- baseURL: https://altoira.sandbox.altoira.com
  baseurl_source: declared
  description: These are the endpoints you will redirect your investors to (these are NOT api endpoints so you cannot use the Try it out tool)
  name: AltoIRA Handoffs API
  phrasing_intents:
  - id: getOauthAuthorize
    intent: Start investor account access approval
    question: How does an investor approve access to their account?
  - id: getOfferingPlatformByPlatformCodeByExternalId
    intent: Complete the funding process for an offering
    question: How does an investor finish funding a deal?
  phrasing_ops: 2
  slug: altoira-handoffs-api
- baseURL: https://altoira.sandbox.altoira.com
  baseurl_source: declared
  description: The actions are performed as the manager of an offering, not as a specific user. Authentication uses the `Basic Auth` header (same as the Offering endpoints)
  name: AltoIRA Investment API
  phrasing_intents:
  - id: getInvestment
    intent: View an investor's investment details
    question: What does a specific investor's investment look like in my offering?
  - id: investmentRefund
    intent: Refund an investor's capital
    question: How do I refund some or all of an investor's capital after the deal closes?
  - id: investmentCancel
    intent: Cancel an investor's investment before funding
    question: Can I cancel an investor's investment before Alto wires the funds?
  - id: investmentDistribution
    intent: Pay out a distribution to an investor
    question: How do I pay a distribution to an investor?
  - id: issueNewCapitalCall
    intent: Issue a new capital call
    question: How do I issue a new capital call to an investor?
  phrasing_ops: 5
  slug: altoira-investment-api
- baseURL: https://altoira.sandbox.altoira.com
  baseurl_source: declared
  description: The actions are performed as the manager of an offering, not as a specific user. Authentication uses the `Basic Auth` header
  name: AltoIRA Offering API
  phrasing_intents:
  - id: getOfferings
    intent: List all offerings
    question: Which offerings have I set up in Alto?
  - id: getOffering
    intent: Get an offering's details
    question: What are the details of one of my offerings?
  - id: createOffering
    intent: Create an offering
    question: How do I create an offering for investors?
  - id: updateOffering
    intent: Update an offering
    question: Can I add a tax ID to an offering after it's created?
  - id: createDocument
    intent: Upload an offering document
    question: How do I upload a document to an offering?
  - id: createDocumentViaZip
    intent: Upload offering documents as a zip
    question: Can I upload all offering documents in one zip file?
  - id: enableOffering
    intent: Allow a user to invest in an offering
    question: How do I let a specific investor participate in an offering?
  phrasing_ops: 7
  slug: altoira-offering-api
- baseURL: https://altoira.sandbox.altoira.com
  baseurl_source: declared
  description: 'These actions are performed within the context of a specific user (uses OAuth2 with an `Authorization: Bearer` header)'
  name: AltoIRA User API
  phrasing_intents:
  - id: getUser
    intent: Get my user account information
    question: What are my user account details?
  - id: updateUser
    intent: Update my user account information
    question: How do I update my address or phone number?
  phrasing_ops: 2
  slug: altoira-user-api
- baseURL: https://altoira.sandbox.altoira.com
  baseurl_source: declared
  description: Provides access to an investor's account. Generates a token to be used with the "user" endpoints below
  name: AltoIRA OAUTH API
  phrasing_intents:
  - id: postOauthToken
    intent: Get an access token for an investor account
    question: How do I get an access token to call the investor endpoints?
  phrasing_ops: 1
  slug: altoira-oauth-api
artifact_total: 21
asyncapis:
- description: Alto pushes investment-lifecycle events to a Platform Partner's registered webhook endpoint so the partner can track an investor's progress through the Direction of Investment (DOI), funding and any p
  name: Alto Investment Status Webhooks
  slug: altoira-investments-asyncapi
- description: ''
  name: Altoira Investments Webhooks
  slug: altoira-investments-webhooks
collections:
- collection_type: open
  name: AltoIRA.com Handoffs API
  slug: open-altoira-handoffs-api
- collection_type: open
  name: AltoIRA.com Investment API
  slug: open-altoira-investment-api
- collection_type: open
  name: AltoIRA.com OAUTH API
  slug: open-altoira-oauth-api
- collection_type: open
  name: AltoIRA.com Offering API
  slug: open-altoira-offering-api
- collection_type: open
  name: AltoIRA.com User API
  slug: open-altoira-user-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.altoira.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://readme.altoira.com/
- group: docs
  title: ''
  type: Documentation
  url: https://readme.altoira.com/docs/understand-the-oauth-process-to-alto
- group: docs
  title: ''
  type: APIReference
  url: https://readme.altoira.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://readme.altoira.com/docs/understand-the-oauth-process-to-alto
- group: operate
  title: ''
  type: Support
  url: https://www.altoira.com/help-center
- group: company
  title: ''
  type: Blog
  url: https://www.altoira.com/insights
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AltoIRA
- group: commercial
  title: ''
  type: Pricing
  url: https://www.altoira.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.altoira.com/register
- group: start
  title: ''
  type: Login
  url: https://app.altoira.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.altoira.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.altoira.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.altoira.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.altoira.com/
- group: design
  href: https://artifacts.apis.io/altoira/lifecycle/altoira-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/altoira-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/altoira/llms/altoira-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/altoira-llms.txt
- group: agent
  href: https://artifacts.apis.io/altoira/well-known/altoira-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/altoira-well-known.yml
- group: auth
  href: https://artifacts.apis.io/altoira/authentication/altoira-authentication.yml
  title: ''
  type: Authentication
  url: authentication/altoira-authentication.yml
- group: auth
  href: https://artifacts.apis.io/altoira/scopes/altoira-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/altoira-scopes.yml
- group: design
  href: https://artifacts.apis.io/altoira/conformance/altoira-conformance.yml
  title: ''
  type: Conformance
  url: conformance/altoira-conformance.yml
- group: auth
  href: https://artifacts.apis.io/altoira/security/altoira-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/altoira-domain-security.yml
- group: design
  href: https://artifacts.apis.io/altoira/conventions/altoira-conventions.yml
  title: ''
  type: Conventions
  url: conventions/altoira-conventions.yml
- group: design
  href: https://artifacts.apis.io/altoira/data-model/altoira-data-model.yml
  title: ''
  type: DataModel
  url: data-model/altoira-data-model.yml
- group: start
  href: https://artifacts.apis.io/altoira/sandbox/altoira-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/altoira-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/altoira/agentic-access/altoira-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/altoira-agentic-access.yml
- group: docs
  href: https://artifacts.apis.io/altoira/openapi/_original/altoira-partner-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/altoira-partner-api-openapi.yml
- group: other
  href: https://artifacts.apis.io/altoira/overlays/altoira-partner-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/altoira-partner-api-overlay.yaml
- group: docs
  href: https://artifacts.apis.io/altoira/asyncapi/altoira-investments-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/altoira-investments-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/altoira/asyncapi/altoira-investments-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/altoira-investments-webhooks.yml
- group: design
  href: https://artifacts.apis.io/altoira/errors/altoira-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/altoira-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/altoira/mcp/altoira-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/altoira-mcp.yml
- group: build
  href: https://artifacts.apis.io/altoira/mcp/altoira-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/altoira-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/altoira/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/altoira/terms/altoira-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/altoira-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/altoira/privacy/altoira-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/altoira-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/altoira/compliance/altoira-compliance.yml
  title: ''
  type: Attestations
  url: compliance/altoira-compliance.yml
- group: other
  href: https://artifacts.apis.io/altoira/eligibility/altoira-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/altoira-eligibility.yml
created: '2026-08-06'
description: Alto (AltoIRA) is a Nashville-based self-directed IRA platform that lets everyday investors hold alternative assets — private equity, venture funds, startups, real estate, farmland, private credit and cryptocurrency — inside tax-advantaged Traditional, Roth and SEP retirement accounts. Alto Trust Company acts as the IRA custodian and Alto Securities, LLC (FINRA/SIPC) operates the Alto Marketplace of curated private-market offerings. Alto reports custody of roughly $2B in assets for about 30,000 self-directed IRA investors and support for more than 2,500 issuers who have raised capital on the platform. For issuers and investment platforms, Alto publishes a partner REST API (the "AltoIRA.com API") on a ReadMe developer hub that covers OAuth investor handoff, offering creation, document upload, investor invitation, investment retrieval, refunds, cancellations, distributions and capital calls, plus an investment-status webhook feed.
image: https://cdn.prod.website-files.com/662048df2bce7baa72aab3f3/662ae161e60cc17317200006_Altologo.svg
layout: provider
modified: '2026-08-06'
name: AltoIRA
nav: Providers
network: true
overview: 'AltoIRA publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Handoffs API, Investment API, Offering API, and 2 more. Tagged areas include Company, Financial Services, Retirement, Self-Directed IRA, and Alternative Investments.


  The AltoIRA catalog on APIs.io includes 2 event-driven AsyncAPI specifications and 1 Spectral governance ruleset.


  AltoIRA''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 31 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: AltoIRA API Rules
  rule_count: 69
  severity_counts:
    error: 63
    hint: 0
    info: 5
    warn: 1
  slug: altoira-rules
scopes:
- name: AltoIRA Scopes
  scope_count: 0
  slug: altoira-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 52.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 48.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.89
  coverage:
    artifact_dirs: 34
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 45.7
    contract_governance: 18.2
    contract_quality: 54.4
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 52.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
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
    score: 27.8
screenshot: https://apis.io/screenshots/altoira/altoira-2026-08-07T161253.png
security:
- kind: authentication
  name: AltoIRA Authentication
  slug: altoira-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: AltoIRA Domain Security
  slug: altoira-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: AltoIRA Trust Center
  slug: altoira-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: Launch an Alto offering
  slug: altoira-launch-offering
  url: https://artifacts.apis.io/altoira/skills/altoira-launch-offering.md
- name: Onboard an investor into an Alto offering
  slug: altoira-onboard-investor
  url: https://artifacts.apis.io/altoira/skills/altoira-onboard-investor.md
- name: Return capital to an Alto IRA
  slug: altoira-return-capital
  url: https://artifacts.apis.io/altoira/skills/altoira-return-capital.md
slug: altoira
tags:
- Company
- Financial Services
- Retirement
- Self-Directed IRA
- Alternative Investments
- Private Markets
- Fintech
- Custody
- Cryptocurrency
- Wealth Management
- Investing
- Capital Raising
website: https://www.altoira.com/
---
