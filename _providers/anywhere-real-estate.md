---
access_model:
  confidence: high
  label: Enterprise · Approval required (portal signup, then Anywhere approval for sandbox and again for production)
  onboarding: approval
  pricing: enterprise
  public: false
  source:
  - https://developers.anywhere.re/docs/how-it-works
  - https://developers.anywhere.re/terms-use-api-license-agreement
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 23
apis:
- description: Endpoints for MLS listings data assembled by Anywhere's MLS Data Platform (MDP), which downloads, processes and enriches listings from multiple MLS sources. Returns listings in canonical RESO format e
  name: Anywhere MLS Data Service API
  slug: mls-data-service
- description: A bundle of APIs representing clean, curated master data for Agent, Office, Company, Staff and Listings entities, plus shared address and property services. Data is normalized from Anywhere and non-An
  name: Anywhere Master Data (MDM) API
  slug: master-data-services
- description: Synchronize marketing data for all Anywhere franchise brands and the brokerage group to an external system. Marketing data includes Company, Office, Agent, Team, Listings and New Development informati
  name: Anywhere Listing Syndication API
  slug: listing-syndication
- description: Real-time search over Anywhere listing details for applications that do not maintain a local data store. Documented as short-response-time and typically used for mobile applications.
  name: Anywhere Dynamic Search API
  slug: dynamic-search
- description: A bundle of APIs for listings submitted through external and internal products, enhancing property listings with SMS Property ID, RealVitalize ID and Dash attribute management.
  name: Anywhere Listing Extensions API
  slug: listingextensions
- description: Synchronize promotion data from Anywhere, covering channels, publication lists in each channel, nominated listings and listings flagged in each publication list. Used to create and update channels and
  name: Anywhere Listings Promotions API
  slug: property-promotions
- description: Listing management metric information for Anywhere franchise brands, including video views, virtual tour views and listing views, available as soon as data is received from Anywhere source systems.
  name: Anywhere Listing Metric API
  slug: realogy-listings-metrics
- description: Synchronize marketing data for all Anywhere franchise brands and brokerages, including Corporate Staff, Company, Office, Agent, Team, Listings and New Developments information.
  name: Anywhere Marketing - Franchise API
  slug: broker-agent-tools
- description: Synchronize Anywhere marketing data together with franchise brokerage production (transaction) details. Marketing detail includes Corporate Staff, Company, Office, Agent, Team, Listings and New Develo
  name: Anywhere Marketing and Transactions API
  slug: broker-agent-tools-plus
- description: Synchronize brokerage production (transaction) data from Anywhere, including Sale and Other Income transactions and the associated buyer and seller information.
  name: Anywhere Transactions - Franchise API
  slug: realogy-broker-production
- description: Write and update data into Anywhere systems, covering Listing, Transaction, Agent, Team, Office and Company data across all Anywhere franchise brands. Backed by the Anywhere Dash back-office platform.
  name: Anywhere Back Office Management API
  slug: backoffice
- description: Read-only access to Anywhere back-office data from the Dash platform, including listing, transaction, agent, team, office and company data.
  name: Anywhere BackOffice Read-only API
  slug: realogyentitiesro
- description: Powers third-party CRM applications to sync lead data with Anywhere source systems so agents can manage leads and contacts in one place. Third-party CRMs can receive, submit and update leads, and quer
  name: Anywhere Leads Management API
  slug: agentcrmintegration
- description: 'Submit a new lead to Anywhere''s referral platform for a specific real estate referral program and share status updates across the customer''s home buying or selling journey, including agent placement, '
  name: Anywhere Referral Leads API
  slug: referralplatformv2
- description: Submit a new lead to Anywhere's referral platform for a specific real estate referral program, creating a connected experience between the client, Anywhere and the agent, with status updates throughou
  name: Anywhere Referral Partner Integration API
  slug: referral-partner-integration
- description: 'An endpoint for third-party CRM integration partners to deliver recruiting activities into Anywhere''s iProspect application, validated against current iProspect business rules to prevent invalid data '
  name: Anywhere Agent Recruiting API
  slug: iprospect
- description: 'Track a consumer''s real estate transaction end to end, giving buyers visibility into the closing process with clear milestones, action items and status updates. Backed by Anywhere Integrated Services '
  name: Anywhere Consumer Journey API
  slug: c2shinningc
- description: 'Manage and access earnest money data for brokered trades: payee search, buyer and seller retrieval for a deal, creation of disbursement records, and retrieval and update of bank and transaction detail'
  name: Anywhere Earnest Money API
  slug: earnestmoney
- description: Exposes Anywhere Integrated Services settlement companies and their details, letting a consuming application retrieve settlement companies by filter criteria with results sorted by proximity.
  name: Anywhere Settlement Company API
  slug: settlement-company-capability
- description: 'Lets corporate clients trigger new relocation initiations or authorizations into Cartus. Authorizations are processed, a new customer file is created in the Cartus case management system, and the new '
  name: Anywhere Relocation Authorization API
  slug: relocationauthorization
- description: Allows HomeAdvisor to integrate its backend services with the RealVitalize backend — accessing enrollment information and adding or updating enrollment-related jobs, invoices and project status.
  name: Anywhere RealVitalize API
  slug: realvitalize-vendor-services
- description: Build and manage user access to Anywhere brand extranet applications and build user access reports. Exposes a user's profile plus the list of applications, brands, companies, master franchises and off
  name: Anywhere User Access Management API
  slug: realogy-user-access
- description: Handles ingestion, routing and assignment of leads for Anywhere brands. Listed on the developer portal home page as a Partner-visibility product; its product page returns HTTP 403 to anonymous visitor
  name: Anywhere Leads Engine API
  slug: anywhere-leads-engine
artifact_total: 27
common:
- group: agent
  href: https://artifacts.apis.io/anywhere-real-estate/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/anywhere-real-estate/lifecycle/anywhere-real-estate-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/anywhere-real-estate-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/anywhere-real-estate/hosts/anywhere-real-estate-hosts.yml
  title: ''
  type: Hosts
  url: hosts/anywhere-real-estate-hosts.yml
- group: build
  href: https://artifacts.apis.io/anywhere-real-estate/integrations/anywhere-real-estate-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/anywhere-real-estate-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/anywhere-real-estate/vendors/anywhere-real-estate-vendors.yml
  title: ''
  type: Vendors
  url: vendors/anywhere-real-estate-vendors.yml
- group: build
  href: https://artifacts.apis.io/anywhere-real-estate/packages/anywhere-real-estate-packages.yml
  title: ''
  type: SDKs
  url: packages/anywhere-real-estate-packages.yml
- group: auth
  href: https://artifacts.apis.io/anywhere-real-estate/authentication/anywhere-real-estate-authentication.yml
  title: Anywhere authentication profile (apiKey header + Okta OAuth 2.0 client credentials)
  type: Authentication
  url: authentication/anywhere-real-estate-authentication.yml
- group: auth
  href: https://artifacts.apis.io/anywhere-real-estate/scopes/anywhere-real-estate-scopes.yml
  title: Anywhere OAuth scopes (App ID URIs) documented on the portal
  type: OAuthScopes
  url: scopes/anywhere-real-estate-scopes.yml
- group: agent
  href: https://artifacts.apis.io/anywhere-real-estate/well-known/anywhere-real-estate-well-known.yml
  title: Anywhere /.well-known/ discovery surface (probed)
  type: WellKnown
  url: well-known/anywhere-real-estate-well-known.yml
- group: design
  href: https://artifacts.apis.io/anywhere-real-estate/conventions/anywhere-real-estate-conventions.yml
  title: Anywhere API conventions (gateway, versioning, key lifecycle, base paths)
  type: Conventions
  url: conventions/anywhere-real-estate-conventions.yml
- group: design
  href: https://artifacts.apis.io/anywhere-real-estate/errors/anywhere-real-estate-problem-types.yml
  title: Anywhere observed error envelopes (Apigee fault + policy rejection)
  type: ErrorCatalog
  url: errors/anywhere-real-estate-problem-types.yml
- group: design
  href: https://artifacts.apis.io/anywhere-real-estate/lifecycle/anywhere-real-estate-lifecycle.yml
  title: Anywhere API lifecycle (versioning, version history, status, deprecation findings)
  type: Lifecycle
  url: lifecycle/anywhere-real-estate-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/anywhere-real-estate/changelog/anywhere-real-estate-changelog.yml
  title: Anywhere developer portal release notes (196 releases, current 1.3.35)
  type: ChangeLog
  url: changelog/anywhere-real-estate-changelog.yml
- group: design
  href: https://artifacts.apis.io/anywhere-real-estate/conformance/anywhere-real-estate-conformance.yml
  title: Anywhere standards conformance (OAuth/OIDC yes, RESO certification no)
  type: Conformance
  url: conformance/anywhere-real-estate-conformance.yml
- group: auth
  title: Cartus (Anywhere) Trust Center - SOC 1, SOC 2 Type 2, ISO/IEC 27001:2022, SOX, GDPR
  type: Compliance
  url: https://trust.anywhere.re/
- group: start
  href: https://artifacts.apis.io/anywhere-real-estate/sandbox/anywhere-real-estate-sandbox.yml
  title: Anywhere sandbox environment, Try It console and Postman flow (approval-gated)
  type: Sandbox
  url: sandbox/anywhere-real-estate-sandbox.yml
- group: build
  href: https://artifacts.apis.io/anywhere-real-estate/packages/anywhere-real-estate-packages.yml
  title: Anywhere public packages (@bspk design system, API Key Rotator toolkit)
  type: Packages
  url: packages/anywhere-real-estate-packages.yml
- group: design
  href: https://artifacts.apis.io/anywhere-real-estate/components/anywhere-real-estate-components.yml
  title: Anywhere llms.txt generated by API Evangelist
  type: Components
  url: components/anywhere-real-estate-components.yml
- group: auth
  href: https://artifacts.apis.io/anywhere-real-estate/security/anywhere-real-estate-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/anywhere-real-estate-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/anywhere-real-estate/security/anywhere-real-estate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anywhere-real-estate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://anywhere.re/
- group: start
  title: ''
  type: Portal
  url: https://developers.anywhere.re/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.anywhere.re/api-products
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.anywhere.re/docs/how-it-works
- group: auth
  title: ''
  type: Authentication
  url: https://developers.anywhere.re/docs/realogy-oauth
- group: auth
  href: https://artifacts.apis.io/anywhere-real-estate/authentication/anywhere-real-estate-okta-prod-authorization-server.json
  title: Anywhere (Realogy) Okta production OAuth 2.0 authorization server metadata
  type: Authentication
  url: authentication/anywhere-real-estate-okta-prod-authorization-server.json
- group: auth
  href: https://artifacts.apis.io/anywhere-real-estate/authentication/anywhere-real-estate-okta-prod-openid-configuration.json
  title: Anywhere (Realogy) Okta production OpenID Connect discovery document
  type: Authentication
  url: authentication/anywhere-real-estate-okta-prod-openid-configuration.json
- group: auth
  href: https://artifacts.apis.io/anywhere-real-estate/authentication/anywhere-real-estate-okta-nonprod-authorization-server.json
  title: Anywhere (Realogy) Okta non-production OAuth 2.0 authorization server metadata
  type: Authentication
  url: authentication/anywhere-real-estate-okta-nonprod-authorization-server.json
- group: start
  title: ''
  type: SignUp
  url: https://developers.anywhere.re/user/register
- group: start
  title: ''
  type: Login
  url: https://developers.anywhere.re/Login
- group: operate
  title: ''
  type: Support
  url: https://developers.anywhere.re/support
- group: operate
  title: ''
  type: StatusPage
  url: https://developers.anywhere.re/status
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.anywhere.re/release-notes
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developers.anywhere.re/terms-use-api-license-agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.anywhere.re/en/global-privacy-notice
- group: company
  title: ''
  type: Blog
  url: https://developers.anywhere.re/get-inspired?type=blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Anywhererealestate
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/anywhere-real-estate-inc/
- group: company
  title: ''
  type: X (Twitter)
  url: https://x.com/anywhere_re
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.anywhere.re/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/realogy
- group: company
  title: ''
  type: Website
  url: https://www.anywhere.re
- group: company
  title: ''
  type: Blog
  url: https://www.anywhere.re/feed/
- group: commercial
  href: https://artifacts.apis.io/anywhere-real-estate/terms/anywhere-real-estate-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/anywhere-real-estate-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/anywhere-real-estate/eligibility/anywhere-real-estate-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/anywhere-real-estate-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/anywhere-real-estate/ai-preferences/anywhere-real-estate-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/anywhere-real-estate-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/anywhere-real-estate/data-license/anywhere-real-estate-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/anywhere-real-estate-data-license.yml
coverage:
  checked: '2026-12-06'
  detail: API specifications redirect to a login page, preventing access to the OpenAPI document.
  evidence:
  - status: 302
    url: https://developers.anywhere.re/api-product/agentcrmintegration/specification
  reason: auth-required
  state: gated
created: '2026-07-26'
description: 'Anywhere Real Estate Inc. (formerly Realogy Holdings Corp., NYSE: HOUS) is one of the largest residential real estate services companies in the United States, headquartered at 175 Park Avenue, Madison, New Jersey. It franchises and operates Better Homes and Gardens Real Estate, CENTURY 21, Coldwell Banker, Coldwell Banker Commercial, Corcoran, ERA and Sotheby''s International Realty; runs the Anywhere Advisors brokerage, the Anywhere Integrated Services title and settlement business, the Anywhere Leads referral network and Cartus relocation. Its own home page states that as of January 9, 2026 Anywhere Real Estate and Compass came together as Compass International Holdings. Unusually for a brokerage, Anywhere operates a genuine Apigee-backed developer portal at developers.anywhere.re that publicly lists 23 documented API products spanning MLS and listing data, marketing syndication, transactions, back office, leads, agent recruiting, earnest money, title settlement, relocation
  and user access. Anywhere is a RESO consumer rather than a RESO certificant: its MLS Data Service returns listings in "canonical RESO format" and its Master Data product uses RESO name space convention, but Anywhere appears nowhere in the RESO Certification Status directory. Access is licensed, not open — every specification, Postman collection and SDK page redirects anonymous visitors to login, and both sandbox and production access require an Anywhere review of up to two business days under a binding API Terms of Use and License Agreement.'
image: https://developers.anywhere.re/sites/default/files/anywhere_favicon.png
layout: provider
modified: '2026-07-26'
name: Anywhere Real Estate
nav: Providers
network: true
overview: 'Anywhere Real Estate is listed with 23 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, United States, Property Listings, MLS, and RESO.


  Anywhere Real Estate''s developer surface includes authentication, changelog, sandbox, developer portal, documentation, getting-started guide, signup flow, and 40 more developer resources.'
random_paper: 23
scopes:
- name: Anywhere Real Estate Scopes
  scope_count: 19
  slug: anywhere-real-estate-scopes
  summary_line: 19 scopes
score:
  band: developing
  composite: 40.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.97
      facet: regulatory
      mean: 20.6
      score: 33.7
      weight: 0.15
    base: 38.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.09
  coverage:
    artifact_dirs: 27
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 76.0
    discoverability: 69.6
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 40.1
  provenance:
    conformance: first-party
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 33.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/anywhere-real-estate/anywhere-real-estate-2026-08-07T161434.png
security:
- kind: authentication
  name: Anywhere Real Estate Authentication
  slug: anywhere-real-estate-authentication
  summary_line: oauth2/apiKey · 2 schemes
- kind: domain-security
  name: Anywhere Real Estate Domain Security
  slug: anywhere-real-estate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Anywhere Real Estate Trust Center
  slug: anywhere-real-estate-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: anywhere-real-estate
tags:
- Real Estate
- United States
- Property Listings
- MLS
- RESO
- Brokerage
- Franchising
- PropTech
- Title
- Escrow
- Relocation
- Leads
- Transaction
- Residential
website: https://anywhere.re/
---
