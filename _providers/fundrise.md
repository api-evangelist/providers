---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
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
    idempotency: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Fundrise Agentic Access
  operation_count: 17
  slug: fundrise-agentic-access
  summary_line: 17 operations · 7 acting
api_count: 1
apis:
- baseURL: https://sandbox.fundrise.com
  baseurl_source: declared
  description: The Acknowledgments API provides acknowledgments needed to place Investments and Liquidations.
  name: Fundrise Acknowledgments API
  slug: fundrise-acknowledgments-api
- baseURL: https://sandbox.fundrise.com
  baseurl_source: declared
  description: '### Getting access To get started, please contact the support team via <a href="mailto:connect@fundrise.com" target="_blank">connect@fundrise.com</a>. ### Terminology - <strong>Client</strong>: This r'
  name: Fundrise Authentication API
  slug: fundrise-authentication-api
- baseURL: https://sandbox.fundrise.com
  baseurl_source: declared
  description: The Clients API provides operations for creating new Clients and updating fields for existing Clients. The Client represents an End-User of the platform. Newly created Clients will have exactly one ac
  name: Fundrise Clients API
  slug: fundrise-clients-api
- baseURL: https://sandbox.fundrise.com
  baseurl_source: declared
  description: The Holdings API contains up-to-date information about the status and performance of a Client's holdings in Fundrise. This endpoint may be used to fetch holding information after a Client's initial Tr
  name: Fundrise Holdings API
  slug: fundrise-holdings-api
- baseURL: https://sandbox.fundrise.com
  baseurl_source: declared
  description: The Investment APIs provide operations for placing and cancelling Investments in various Offerings on behalf of an authenticated Client.
  name: Fundrise Investments API
  slug: fundrise-investments-api
- baseURL: https://sandbox.fundrise.com
  baseurl_source: declared
  description: The Liquidations APIs provide operations for a Client to place a Liquidation request. A Liquidation request results in selling shares in exchange for dollars.
  name: Fundrise Liquidations API
  slug: fundrise-liquidations-api
- baseURL: https://sandbox.fundrise.com
  baseurl_source: declared
  description: The Offerings API contains information about all Offerings available via Fundrise Connect and documents associated with those offerings. Each Offering has a status indicating whether or not they are a
  name: Fundrise Offerings API
  slug: fundrise-offerings-api
- baseURL: https://sandbox.fundrise.com
  baseurl_source: declared
  description: The Tax Form API provides operations for fetching tax document information for a given tax year.
  name: Fundrise Tax Forms API
  slug: fundrise-tax-forms-api
- baseURL: https://sandbox.fundrise.com
  baseurl_source: declared
  description: The Transactions API provides operations for fetching Transactions (individual or bulk) on behalf of authenticated Clients.
  name: Fundrise Transactions API
  slug: fundrise-transactions-api
arazzos:
- description: 'The primary Fundrise Connect flow, modelled from the sequence Fundrise publishes under the "Workflow Example" tag of its own OpenAPI: create a Client, exchange the issued refresh token for a Client ac'
  name: Fundrise Connect — onboard a Client and place an Investment
  slug: fundrise-onboard-client-and-invest
artifact_total: 29
collections:
- collection_type: open
  name: Fundrise Connect (External API) Acknowledgments API
  slug: open-fundrise-acknowledgments-api
- collection_type: open
  name: Fundrise Connect (External API) Authentication API
  slug: open-fundrise-authentication-api
- collection_type: open
  name: Fundrise Connect (External API) Clients API
  slug: open-fundrise-clients-api
- collection_type: open
  name: Fundrise Connect (External API) Holdings API
  slug: open-fundrise-holdings-api
- collection_type: open
  name: Fundrise Connect (External API) Investments API
  slug: open-fundrise-investments-api
- collection_type: open
  name: Fundrise Connect (External API) Liquidations API
  slug: open-fundrise-liquidations-api
- collection_type: open
  name: Fundrise Connect (External API) Offerings API
  slug: open-fundrise-offerings-api
- collection_type: open
  name: Fundrise Connect (External API) Tax Forms API
  slug: open-fundrise-tax-forms-api
- collection_type: open
  name: Fundrise Connect (External API) Transactions API
  slug: open-fundrise-transactions-api
common:
- group: operate
  href: https://artifacts.apis.io/fundrise/rate-limits/fundrise-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fundrise-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/fundrise/capabilities/fundrise-capability-edges.yml
  title: Fundrise Business Capability Map
  type: CapabilityMap
  url: capabilities/fundrise-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fundrise/mcp/fundrise-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/fundrise-mcp.yml
- group: other
  href: https://artifacts.apis.io/fundrise/overlays/fundrise-connect-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fundrise-connect-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://fundrise.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://fundrise.com/connect-api
- group: docs
  title: ''
  type: Documentation
  url: https://connect.fundrise.com/
- group: docs
  title: ''
  type: APIReference
  url: https://connect.fundrise.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://connect.fundrise.com/#tag/Authentication
- group: start
  title: ''
  type: SignUp
  url: https://fundrise.com/checkout-start
- group: start
  title: ''
  type: Login
  url: https://fundrise.com/login
- group: operate
  title: ''
  type: Support
  url: https://fundrise.com/help
- group: operate
  title: ''
  type: HelpCenter
  url: https://fundrise.com/help
- group: company
  title: ''
  type: Blog
  url: https://fundrise.com/education
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fundrise
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fundrise.com/website-documents/Terms%20of%20Service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fundrise.com/privacy-policy.html
- group: auth
  title: ''
  type: Security
  url: https://fundrise.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/fundrise/well-known/fundrise-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fundrise-security.txt
- group: agent
  href: https://artifacts.apis.io/fundrise/well-known/fundrise-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fundrise-well-known.yml
- group: auth
  href: https://artifacts.apis.io/fundrise/security/fundrise-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fundrise-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fundrise/security/fundrise-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fundrise-domain-security.yml
- group: other
  href: https://artifacts.apis.io/fundrise/well-known/fundrise-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/fundrise-openid-configuration.json
- group: agent
  href: https://artifacts.apis.io/fundrise/llms/fundrise-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fundrise-llms.txt
- group: agent
  href: https://artifacts.apis.io/fundrise/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/fundrise/privacy/fundrise-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fundrise-privacy-policy.yml
created: '2026-08-04'
description: 'Fundrise is a Washington, DC based financial technology company that gives individual investors direct access to private-market alternative assets — private real estate, private credit, and venture capital — through a family of non-traded funds it sponsors and manages. Founded in 2012 and an early user of the SEC''s Regulation A+ exemption, Fundrise packages institutional-grade private investments into low-minimum vehicles bought and held entirely online. Its developer-facing surface is Fundrise Connect, a REST API that lets banks, brokerages, investment apps and other financial platforms natively onboard their own end users (\"Clients\") into Fundrise offerings: create and update Clients, retrieve open Offerings and their historical daily NAV, fetch the offering documents and acknowledgments a Client must sign, place and cancel investments, request and cancel share liquidations, and read back holdings, transactions and tax forms. Access is gated — partners request credentials
  from the Fundrise Connect team — and the API is documented publicly with an OpenAPI 3.1 definition.'
image: https://fundrise.com/favicon.ico
layout: provider
modified: '2026-08-04'
name: Fundrise
nav: Providers
network: true
overview: 'Fundrise publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Acknowledgments API, Authentication API, Clients API, and 6 more. Tagged areas include Company, Financial Services, Investing, Real Estate, and Private Credit.


  The Fundrise catalog on APIs.io includes 1 Spectral governance ruleset.


  Fundrise''s developer surface includes documentation, API reference, getting-started guide, signup flow, support, engineering blog, and 20 more developer resources.'
random_paper: 24
rate_limits:
- limit_count: 0
  name: Fundrise Rate Limits
  slug: fundrise-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Fundrise API Rules
  rule_count: 59
  severity_counts:
    error: 52
    hint: 0
    info: 4
    warn: 3
  slug: fundrise-rules
scopes:
- name: Fundrise Scopes
  scope_count: 2
  slug: fundrise-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 42.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.38
      facet: regulatory
      mean: 15.1
      score: 37.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.15
  coverage:
    artifact_dirs: 31
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 18.1
    contract_governance: 18.2
    contract_quality: 59.1
    developer_ergonomics: 50.6
    discoverability: 66.1
    operational_transparency: 16.7
  previous_composite: 42.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fundrise/fundrise-2026-08-17T123444.png
security:
- kind: authentication
  name: Fundrise Authentication
  slug: fundrise-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Fundrise Domain Security
  slug: fundrise-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Fundrise Vulnerability Disclosure
  slug: fundrise-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: Request and manage a Fundrise share liquidation
  slug: fundrise-liquidate-shares
  url: https://artifacts.apis.io/fundrise/skills/fundrise-liquidate-shares.md
- name: Onboard a Fundrise Client and place an Investment
  slug: fundrise-onboard-client-and-invest
  url: https://artifacts.apis.io/fundrise/skills/fundrise-onboard-client-and-invest.md
- name: Read a Fundrise Client's portfolio, transactions and tax forms
  slug: fundrise-read-portfolio-and-tax
  url: https://artifacts.apis.io/fundrise/skills/fundrise-read-portfolio-and-tax.md
slug: fundrise
tags:
- Company
- Financial Services
- Investing
- Real Estate
- Private Credit
- Venture Capital
- Alternative Assets
- Wealth Management
- Fintech
- Embedded Investing
website: https://fundrise.com/
---
