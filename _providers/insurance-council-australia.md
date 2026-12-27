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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.2
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'The public WordPress REST API (wp-json) of the Insurance Council of Australia website at insurancecouncil.com.au: the route index of the site''s content management system, catalogued as one site surfac'
  name: Insurance Council of Australia Website (WordPress REST)
  slug: insurancecouncil-com-au-website-wordpress-rest
- description: A WordPress MCP adapter server route is registered on the ICA estate in the mcp namespace, alongside a wp-abilities/v1 namespace. Namespace discovery at /wp-json/mcp returns HTTP 200 and lists the ada
  name: Insurance Council of Australia WordPress MCP Adapter (gated)
  slug: mcp-adapter
- description: The ICA publishes its news, media releases, catastrophe declarations and resource updates as a standard RSS 2.0 feed at /feed/, served as application/rss+xml. This is the only first-party machine-read
  name: Insurance Council of Australia News RSS Feed
  slug: news-rss-feed
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/insurance-council-australia/security/insurance-council-australia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/insurance-council-australia-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/insurance-council-australia/authentication/insurance-council-australia-authentication.yml
  title: ''
  type: Authentication
  url: authentication/insurance-council-australia-authentication.yml
- group: auth
  href: https://artifacts.apis.io/insurance-council-australia/scopes/insurance-council-australia-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/insurance-council-australia-scopes.yml
- group: agent
  href: https://artifacts.apis.io/insurance-council-australia/well-known/insurance-council-australia-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/insurance-council-australia-well-known.yml
- group: other
  href: https://artifacts.apis.io/insurance-council-australia/well-known/insurance-council-australia-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/insurance-council-australia-openid-configuration.json
- group: design
  href: https://artifacts.apis.io/insurance-council-australia/conventions/insurance-council-australia-conventions.yml
  title: ''
  type: Conventions
  url: conventions/insurance-council-australia-conventions.yml
- group: design
  href: https://artifacts.apis.io/insurance-council-australia/errors/insurance-council-australia-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/insurance-council-australia-problem-types.yml
- group: design
  href: https://artifacts.apis.io/insurance-council-australia/data-model/insurance-council-australia-data-model.yml
  title: ''
  type: DataModel
  url: data-model/insurance-council-australia-data-model.yml
- group: design
  href: https://artifacts.apis.io/insurance-council-australia/conformance/insurance-council-australia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/insurance-council-australia-conformance.yml
- group: design
  href: https://artifacts.apis.io/insurance-council-australia/lifecycle/insurance-council-australia-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/insurance-council-australia-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/insurance-council-australia/mcp/insurance-council-australia-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/insurance-council-australia-mcp.yml
- group: agent
  href: https://artifacts.apis.io/insurance-council-australia/llms/insurance-council-australia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/insurance-council-australia-llms.txt
- group: other
  href: https://artifacts.apis.io/insurance-council-australia/discovery/insurance-council-australia-wp-json-root.json
  title: ''
  type: DiscoveryDocument
  url: discovery/insurance-council-australia-wp-json-root.json
- group: company
  title: ''
  type: Website
  url: https://insurancecouncil.com.au/
- group: company
  title: ''
  type: About
  url: https://insurancecouncil.com.au/about-us/our-role/
- group: start
  title: ''
  type: Portal
  url: https://memberportal.insurancecouncil.com.au/
- group: docs
  title: ''
  type: Documentation
  url: https://insurancecouncil.com.au/industry-members/data-hub/
- group: docs
  title: ''
  type: Documentation
  url: https://insurancecouncil.com.au/code-of-practice/
- group: docs
  title: ''
  type: Documentation
  url: https://insurancecouncil.com.au/news-hub/current-catastrophes/
- group: other
  title: ''
  type: Dataset
  url: https://insurancecouncil.com.au/wp-content/uploads/2026/07/ICA-Historical-Normalised-Catastrophe-Master-Updated-2026_06.xlsx
- group: other
  title: ''
  type: Dataset
  url: https://insurancecouncil.com.au/ica-reports/
- group: company
  title: ''
  type: Blog
  url: https://insurancecouncil.com.au/news-hub/
- group: operate
  title: ''
  type: Support
  url: https://insurancecouncil.com.au/about-us/get-in-touch/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://insurancecouncil.com.au/about-us/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://insurancecouncil.com.au/about-us/disclaimer/
- group: start
  title: ''
  type: Login
  url: https://memberportal.insurancecouncil.com.au/
- group: other
  title: ''
  type: RSSFeed
  url: https://insurancecouncil.com.au/feed/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/insurance-council-of-australia/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/icaus
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/insurancecouncil
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/InsuranceCouncilofAustralia
- group: commercial
  href: https://artifacts.apis.io/insurance-council-australia/terms/insurance-council-australia-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/insurance-council-australia-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/insurance-council-australia/privacy/insurance-council-australia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/insurance-council-australia-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/insurance-council-australia/ai-preferences/insurance-council-australia-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/insurance-council-australia-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/insurance-council-australia/data-license/insurance-council-australia-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/insurance-council-australia-data-license.yml
created: '2026-07-25'
description: 'The Insurance Council of Australia (ICA) is the representative body for Australia''s general insurance industry, whose members write approximately 90% of total premium income for private sector general insurers and reinsurers, spanning home and contents, motor, travel, liability, professional indemnity, commercial property and directors and officers lines. The ICA administers the General Insurance Code of Practice, issues catastrophe and significant event declarations, operates the member Data Hub that reports claim counts, incurred losses and closed rates for declared events, and advocates on resilience, climate risk, building standards and insurance affordability. It is a market body rather than a carrier — it sells no policies and exposes no quote, bind, issue or FNOL API. Its API posture is partner-gated with no public developer program: developer, developers, docs and api subdomains do not resolve, and /developers/, /developer/, /partners/ and /integrations/ all return
  404. The only integration surface is the member portal at memberportal.insurancecouncil.com.au, an Azure AD B2C (OpenID Connect authorization code) login wall for member insurers. Catastrophe and resilience data is published as PDF reports and a downloadable XLSX master file rather than through an API, and no ACORD, AL3 or NGDS reference appears anywhere on the site — Australia''s insurance data seam is the Consumer Data Right, which was designated for general insurance and then deferred.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at insurancecouncil.com.au over HTTP.
  name: Insurance Council of Australia MCP Server
  slug: insurance-council-australia-wordpress-mcp
modified: '2026-07-25'
name: Insurance Council of Australia
nav: Providers
network: true
overview: 'Insurance Council of Australia is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Australia, General Insurance, Industry Association, and Property and Casualty.


  Insurance Council of Australia''s developer surface includes authentication, developer portal, documentation, engineering blog, support, YouTube channel, and 29 more developer resources.'
random_paper: 13
scopes:
- name: Insurance Council of Australia Scopes
  scope_count: 1
  slug: insurance-council-australia-scopes
  summary_line: 1 scope · authorizationCode/implicit
score:
  band: emerging
  composite: 23.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 16.6
      score: 26.2
      weight: 0.15
    base: 22.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.83
  coverage:
    artifact_dirs: 21
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 63.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 23.8
  provenance:
    conformance: derived
    mcp: site-plugin
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 26.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/insurance-council-australia/insurance-council-australia-2026-07-25T222633.png
security:
- kind: authentication
  name: Insurance Council of Australia Authentication
  slug: insurance-council-australia-authentication
  summary_line: none/openIdConnect · 3 schemes
- kind: domain-security
  name: Insurance Council of Australia Domain Security
  slug: insurance-council-australia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: insurance-council-australia
tags:
- Insurance
- Australia
- General Insurance
- Industry Association
- Property and Casualty
- Claims
- Catastrophe
- Risk Data
- Code of Practice
website: https://insurancecouncil.com.au/
---
