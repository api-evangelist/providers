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
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 35
  human_in_the_loop: 1
  name: Ki Insurance Agentic Access
  operation_count: 109
  slug: ki-insurance-agentic-access
  summary_line: 109 operations · 35 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.ki-insurance.com
  baseurl_source: declared
  description: The Administration API from Ki Insurance — 4 operation(s) for administration.
  name: Ki Insurance Administration API
  slug: ki-insurance-administration-api
- baseURL: https://app.ki-insurance.com
  baseurl_source: declared
  description: The Broking Houses API from Ki Insurance — 5 operation(s) for broking houses.
  name: Ki Insurance Broking Houses API
  slug: ki-insurance-broking-houses-api
- baseURL: https://app.ki-insurance.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Classes of Business API from Ki Insurance — 1 operation(s) for classes of business.
  name: Ki Insurance Classes of Business API
  slug: ki-insurance-classes-of-business-api
- baseURL: https://app.ki-insurance.com
  baseurl_source: declared
  description: The Configuration API from Ki Insurance — 1 operation(s) for configuration.
  name: Ki Insurance Configuration API
  slug: ki-insurance-configuration-api
- baseURL: https://app.ki-insurance.com
  baseurl_source: declared
  description: The Dashboard API from Ki Insurance — 2 operation(s) for dashboard.
  name: Ki Insurance Dashboard API
  slug: ki-insurance-dashboard-api
- baseURL: https://app.ki-insurance.com
  baseurl_source: declared
  description: The Facilities API from Ki Insurance — 4 operation(s) for facilities.
  name: Ki Insurance Facilities API
  slug: ki-insurance-facilities-api
- baseURL: https://app.ki-insurance.com
  baseurl_source: declared
  description: The Indications API from Ki Insurance — 2 operation(s) for indications.
  name: Ki Insurance Indications API
  slug: ki-insurance-indications-api
- baseURL: https://app.ki-insurance.com
  baseurl_source: declared
  description: The Leads API from Ki Insurance — 3 operation(s) for leads.
  name: Ki Insurance Leads API
  slug: ki-insurance-leads-api
- baseURL: https://app.ki-insurance.com
  baseurl_source: declared
  description: The Market Leaders API from Ki Insurance — 4 operation(s) for market leaders.
  name: Ki Insurance Market Leaders API
  slug: ki-insurance-market-leaders-api
- baseURL: https://app.ki-insurance.com
  baseurl_source: declared
  description: The Master Data API from Ki Insurance — 39 operation(s) for master data.
  name: Ki Insurance Master Data API
  slug: ki-insurance-master-data-api
- baseURL: https://app.ki-insurance.com
  baseurl_source: declared
  description: The Pipeline API from Ki Insurance — 2 operation(s) for pipeline.
  name: Ki Insurance Pipeline API
  slug: ki-insurance-pipeline-api
- baseURL: https://app.ki-insurance.com
  baseurl_source: declared
  description: The Quotes API from Ki Insurance — 15 operation(s) for quotes.
  name: Ki Insurance Quotes API
  slug: ki-insurance-quotes-api
- baseURL: https://app.ki-insurance.com
  baseurl_source: declared
  description: The Risk Codes API from Ki Insurance — 1 operation(s) for risk codes.
  name: Ki Insurance Risk Codes API
  slug: ki-insurance-risk-codes-api
- baseURL: https://app.ki-insurance.com
  baseurl_source: declared
  description: The Schedule of Values API from Ki Insurance — 2 operation(s) for schedule of values.
  name: Ki Insurance Schedule of Values API
  slug: ki-insurance-schedule-of-values-api
- baseURL: https://app.ki-insurance.com
  baseurl_source: declared
  description: The Slip Extraction API from Ki Insurance — 5 operation(s) for slip extraction.
  name: Ki Insurance Slip Extraction API
  slug: ki-insurance-slip-extraction-api
- baseURL: https://app.ki-insurance.com
  baseurl_source: declared
  description: The Support API from Ki Insurance — 1 operation(s) for support.
  name: Ki Insurance Support API
  slug: ki-insurance-support-api
- baseURL: https://app.ki-insurance.com
  baseurl_source: declared
  description: The Telemetry API from Ki Insurance — 1 operation(s) for telemetry.
  name: Ki Insurance Telemetry API
  slug: ki-insurance-telemetry-api
- baseURL: https://app.ki-insurance.com
  baseurl_source: declared
  description: The Users API from Ki Insurance — 10 operation(s) for users.
  name: Ki Insurance Users API
  slug: ki-insurance-users-api
arazzos:
- description: Create a quote on Ki's partner-gated broker platform, attach the schedule of values, geocode it, run Ki's algorithmic pricing and retrieve the priced quote document. Every operationId below exists ver
  name: Ki — quote a risk and run the follow algorithm
  slug: ki-insurance-quote-and-price
- description: 'Ki''s slip extraction pipeline: register the slip upload, execute the extraction job, poll it to completion, read the result and promote it into a quote. Every operationId exists verbatim in the refere'
  name: Ki — turn a broker slip into a quote
  slug: ki-insurance-slip-to-quote
artifact_total: 30
collections:
- collection_type: open
  name: Ki Broker Trading Platform API (observed)
  slug: open-ki-insurance-broker-platform
common:
- group: other
  href: https://artifacts.apis.io/ki-insurance/overlays/ki-insurance-broker-platform-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ki-insurance-broker-platform-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://ki-insurance.com/
- group: company
  title: ''
  type: About
  url: https://ki-insurance.com/about/
- group: company
  title: ''
  type: Blog
  url: https://ki-insurance.com/news/
- group: company
  title: ''
  type: Partners
  url: https://ki-insurance.com/capacity-partners/
- group: start
  title: ''
  type: SignUp
  url: https://app.ki-insurance.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.ki-insurance.com/policies/2025/11/16/Ki_Website_Terms.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.ki-insurance.com/policies/2025/V2/Ki_Privacy_Policy.pdf
- group: other
  title: ''
  type: CookiePolicy
  url: https://app.ki-insurance.com/policies/2025/Ki_Cookie_Policy.pdf
- group: auth
  href: https://artifacts.apis.io/ki-insurance/authentication/ki-insurance-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ki-insurance-authentication.yml
- group: other
  title: ''
  type: OpenIDConnect
  url: https://login.ki-insurance.com/.well-known/openid-configuration
- group: auth
  href: https://artifacts.apis.io/ki-insurance/scopes/ki-insurance-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ki-insurance-scopes.yml
- group: agent
  href: https://artifacts.apis.io/ki-insurance/well-known/ki-insurance-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ki-insurance-well-known.yml
- group: auth
  href: https://artifacts.apis.io/ki-insurance/security/ki-insurance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ki-insurance-domain-security.yml
- group: design
  href: https://artifacts.apis.io/ki-insurance/conformance/ki-insurance-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ki-insurance-conformance.yml
- group: design
  href: https://artifacts.apis.io/ki-insurance/lifecycle/ki-insurance-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ki-insurance-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ki-insurance/conventions/ki-insurance-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ki-insurance-conventions.yml
- group: design
  href: https://artifacts.apis.io/ki-insurance/errors/ki-insurance-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ki-insurance-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ki-insurance/data-model/ki-insurance-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ki-insurance-data-model.yml
- group: agent
  href: https://artifacts.apis.io/ki-insurance/llms/ki-insurance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ki-insurance-llms.txt
- group: agent
  href: https://artifacts.apis.io/ki-insurance/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/ki-insurance/mcp/ki-insurance-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/ki-insurance-mcp.yml
- group: build
  href: https://artifacts.apis.io/ki-insurance/mcp/ki-insurance-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/ki-insurance-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ki-insurance/agentic-access/ki-insurance-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ki-insurance-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ki-insurance/arazzo/ki-insurance-quote-and-price.yml
  title: Quote a risk and run the follow algorithm
  type: Arazzo
  url: arazzo/ki-insurance-quote-and-price.yml
- group: design
  href: https://artifacts.apis.io/ki-insurance/arazzo/ki-insurance-slip-to-quote.yml
  title: Turn a broker slip into a quote
  type: Arazzo
  url: arazzo/ki-insurance-slip-to-quote.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Ki-Insurance
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ki-insurance
- group: company
  title: ''
  type: Careers
  url: https://ki-insurance.com/careers/
- group: commercial
  href: https://artifacts.apis.io/ki-insurance/terms/ki-insurance-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ki-insurance-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ki-insurance/privacy/ki-insurance-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ki-insurance-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ki-insurance/eligibility/ki-insurance-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ki-insurance-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ki-insurance/data-license/ki-insurance-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ki-insurance-data-license.yml
created: '2026-07-25'
description: 'Ki is the first fully digital, algorithmically driven syndicate at Lloyd''s of London, launched in 2020 out of Brit with Google Cloud and University College London and capitalised with US$500m from Blackstone Tactical Opportunities and Fairfax Financial. Operating from the United Kingdom as Lloyd''s Syndicate 1618, Ki writes follow-only capacity across specialty lines — property, casualty and specialty — quoting risks that a lead underwriter has already priced, in seconds rather than days, through an algorithm rather than a face-to-face negotiation in the Room. Brokers reach Ki through app.ki-insurance.com, a partner-gated single-page platform behind an Auth0 authorization-code login, and Ki announced a "Broker API" in May 2021 that lets partner broking platforms request quotes directly from the algorithm. That API posture is entirely partner-gated: there is no developer portal, no public reference documentation, no self-serve signup, no provider-published OpenAPI or Postman
  collection, and no public webhook or event catalog. What is observable is the platform API itself — Ki''s own broker client ships a complete endpoint registry in its public JavaScript bundle, exposing a same-origin REST surface of roughly a hundred JSON operations across quotes, quote lines, pricing, schedules of values, slip extraction, leads, pipeline, broking houses, nominated leads and Lloyd''s risk codes, all authorised with an Auth0 bearer token. API Evangelist has derived an observed OpenAPI from that bundle. Ki remains the archetype of the United Kingdom''s London-market pattern: genuinely advanced machine-to-machine insurance placement infrastructure, aimed at brokers and syndicates rather than at developers, and therefore effectively invisible from the outside.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-25'
name: Ki Insurance
nav: Providers
network: true
overview: 'Ki Insurance publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Administration API, Broking Houses API, Classes of Business API, and 15 more. Tagged areas include Insurance, United Kingdom, Lloyd''s of London, Specialty Insurance, and Property and Casualty.


  The Ki Insurance catalog on APIs.io includes 1 Spectral governance ruleset.


  Ki Insurance''s developer surface includes engineering blog, signup flow, authentication, and 30 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Ki Insurance API Rules
  rule_count: 59
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 2
  slug: ki-insurance-rules
scopes:
- name: Ki Insurance Scopes
  scope_count: 14
  slug: ki-insurance-scopes
  summary_line: 14 scopes · authorizationCode
score:
  band: emerging
  composite: 24.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 16.6
      score: 27.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 23.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.14
  coverage:
    artifact_dirs: 28
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 16.1
    developer_ergonomics: 15.7
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 24.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 18
      marker_coverage: 100.0
      total: 18
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ki-insurance/ki-insurance-2026-07-25T223715.png
security:
- kind: authentication
  name: Ki Insurance Authentication
  slug: ki-insurance-authentication
  summary_line: http/openIdConnect/oauth2 · 3 schemes
- kind: domain-security
  name: Ki Insurance Domain Security
  slug: ki-insurance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Take an indication through to a firm order note
  slug: ki-insurance-indication-to-firm-order
  url: https://artifacts.apis.io/ki-insurance/skills/ki-insurance-indication-to-firm-order.md
- name: Review the Ki broker pipeline
  slug: ki-insurance-pipeline-review
  url: https://artifacts.apis.io/ki-insurance/skills/ki-insurance-pipeline-review.md
- name: Quote a risk and run Ki's follow algorithm
  slug: ki-insurance-quote-and-price
  url: https://artifacts.apis.io/ki-insurance/skills/ki-insurance-quote-and-price.md
- name: Turn a broker slip into a Ki quote
  slug: ki-insurance-slip-to-quote
  url: https://artifacts.apis.io/ki-insurance/skills/ki-insurance-slip-to-quote.md
slug: ki-insurance
tags:
- Insurance
- United Kingdom
- Lloyd's of London
- Specialty Insurance
- Property and Casualty
- Underwriting
- Insurtech
- Brokerage
- Algorithmic Underwriting
- Reinsurance
website: https://ki-insurance.com/
---
