---
access_model:
  confidence: medium
  gated: none
  gated_conflict: 'x-api-posture: private but 2 published API entries'
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Rightmove Agentic Access
  operation_count: 4
  slug: rightmove-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 1
apis:
- description: The Real Time Data Feed (RTDF) is Rightmove's incremental HTTPS/JSON interface for UK sales, lettings and overseas sales listings, used by estate agency CRM and feed provider software rather than by e
  name: Rightmove Real Time Data Feed API
  slug: rightmove-real-time-data-feed-api
- baseURL: https://api-services.rightmove.co.uk
  baseurl_source: declared
  description: Create, Updated, Remove and Retrieve properties
  name: Rightmove Property API
  slug: rightmove-property-api
artifact_total: 12
collections:
- collection_type: open
  name: Commercial Listings API
  slug: open-rightmove-commercial-listings
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.rightmove.co.uk/news/feed/
- group: other
  href: https://artifacts.apis.io/rightmove/capabilities/rightmove-capability-edges.yml
  title: Rightmove Business Capability Map
  type: CapabilityMap
  url: capabilities/rightmove-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/rightmove/mcp/rightmove-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/rightmove-mcp.yml
- group: agent
  href: https://artifacts.apis.io/rightmove/agentic-access/rightmove-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rightmove-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/rightmove/security/rightmove-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rightmove-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/rightmove/scopes/rightmove-scopes.yml
  title: No scope model - scopes are not implemented (recorded absence)
  type: OAuthScopes
  url: scopes/rightmove-scopes.yml
- group: auth
  href: https://artifacts.apis.io/rightmove/authentication/rightmove-authentication.yml
  title: OAuth2 client credentials (Commercial) + mutual TLS (RTDF)
  type: Authentication
  url: authentication/rightmove-authentication.yml
- group: design
  href: https://artifacts.apis.io/rightmove/conventions/rightmove-conventions.yml
  title: Auth, idempotency, pagination, versioning, tracing, media and error semantics
  type: Conventions
  url: conventions/rightmove-conventions.yml
- group: design
  href: https://artifacts.apis.io/rightmove/conventions/rightmove-conventions.yml
  title: Idempotent upsert keyed on the client-supplied reference (PUT) / Agent_Ref (RTDF) - no Idempotency-Key header
  type: Idempotency
  url: conventions/rightmove-conventions.yml
- group: design
  href: https://artifacts.apis.io/rightmove/errors/rightmove-problem-types.yml
  title: Commercial Listings ProblemDetail catalogue (RFC 7807-shaped)
  type: ErrorCatalog
  url: errors/rightmove-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/rightmove/rate-limits/rightmove-rate-limits.yml
  title: 429 with a 60-second quota window; quota value not published
  type: RateLimits
  url: rate-limits/rightmove-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/rightmove/lifecycle/rightmove-lifecycle.yml
  title: Versioning, deprecation practice, maturity and SLA posture
  type: Lifecycle
  url: lifecycle/rightmove-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/rightmove/changelog/rightmove-changelog.yml
  title: Dated release history for both APIs (v0.1.0 to v2.1.6)
  type: ChangeLog
  url: changelog/rightmove-changelog.yml
- group: design
  href: https://artifacts.apis.io/rightmove/data-model/rightmove-data-model.yml
  title: Building/Space entity graph derived from the OpenAPI
  type: DataModel
  url: data-model/rightmove-data-model.yml
- group: design
  href: https://artifacts.apis.io/rightmove/conformance/rightmove-conformance.yml
  title: Standards conformance incl. the RESO/OData absence
  type: Conformance
  url: conformance/rightmove-conformance.yml
- group: start
  href: https://artifacts.apis.io/rightmove/sandbox/rightmove-sandbox.yml
  title: api-test staging environment and the supervised testing cycle
  type: Sandbox
  url: sandbox/rightmove-sandbox.yml
- group: build
  href: https://artifacts.apis.io/rightmove/packages/rightmove-packages.yml
  title: Community libraries only - Rightmove publishes no first-party SDK
  type: Packages
  url: packages/rightmove-packages.yml
- group: agent
  href: https://artifacts.apis.io/rightmove/skills/_index.yml
  title: Packaged agent skills for the Commercial Listings API
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/rightmove/llms/rightmove-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rightmove-llms.txt
- group: other
  href: https://artifacts.apis.io/rightmove/overlays/rightmove-commercial-listings-overlay.yaml
  title: API Evangelist enhancements for the Commercial Listings OpenAPI
  type: Overlay
  url: overlays/rightmove-commercial-listings-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.rightmove.co.uk/
- group: start
  title: Rightmove APIs - Early adopters
  type: DeveloperPortal
  url: https://api-docs.rightmove.co.uk/
- group: docs
  title: Rightmove Automated Datafeed (ADF) Specifications
  type: Documentation
  url: https://www.rightmove.co.uk/adf.html
- group: docs
  title: Rightmove Automated Data Feed v4.0n (New Homes bulk XML file feed, not an HTTP API)
  type: Specification
  url: https://media.rightmove.co.uk/ps/pdf/guides/ADF_V4n_specification.pdf
- group: commercial
  title: RTDF End User Licence Agreement
  type: License
  url: https://media.rightmove.co.uk/ps/pdf/guides/adf/RTDF_EULA.pdf
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rightmove.co.uk/c/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rightmove.co.uk/c/privacy-policy/
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.rightmove.co.uk/apis
- group: start
  title: ''
  type: GettingStarted
  url: https://api-docs.rightmove.co.uk/get-started
- group: start
  title: Portal account registration (does NOT yield working API credentials - those come from the Data Feed Team)
  type: SignUp
  url: https://api-docs.rightmove.co.uk/accounts/create
- group: start
  title: ADF Provider Contact Form
  type: Onboarding
  url: https://media.rightmove.co.uk/ps/pdf/guides/adf/Provider_Contact_Form.pdf
- group: build
  title: 15 public repos, all hiring/interview exercises - no SDK, spec or client library
  type: GitHubOrganization
  url: https://github.com/rightmove
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rightmove
- group: company
  title: ''
  type: InvestorRelations
  url: https://plc.rightmove.co.uk/
- group: company
  title: ''
  type: Blog
  url: https://www.rightmove.co.uk/news/
- group: operate
  title: ''
  type: Support
  url: mailto:adfsupport@rightmove.co.uk
- group: commercial
  href: https://artifacts.apis.io/rightmove/terms/rightmove-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rightmove-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rightmove/privacy/rightmove-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rightmove-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rightmove/eligibility/rightmove-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rightmove-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rightmove/ai-preferences/rightmove-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rightmove-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rightmove/data-license/rightmove-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rightmove-data-license.yml
created: '2026-07-26'
description: Rightmove is the United Kingdom's largest residential property portal, operated by Rightmove Group Limited (Milton Keynes) and listed on the London Stock Exchange as Rightmove plc. It aggregates for-sale, to-let, new-homes, commercial and overseas listings supplied by member estate agents, letting agents and new-homes developers, and monetises the audience by charging those agents for advertising rather than by licensing data. The UK has no MLS, so Rightmove sits at the demand end of the value chain and its inbound feeds — not any cooperative database — are the machine-readable surface. Its API posture is publish-in, not read-out - the documented APIs let an agent's CRM or feed provider push listings into Rightmove, and there is no public API for reading listings, sold prices or valuations. A public Apigee developer portal at api-docs.rightmove.co.uk ("Rightmove APIs - Early adopters") anonymously serves a real OpenAPI 3.0.1 contract for the Commercial Listings API, and www.rightmove.co.uk/adf.html
  publishes the Real Time Data Feed specification, but working credentials for every environment are issued case by case by the Rightmove Data Feed Team and use is governed by a binding End User Licence Agreement. No RESO Web API or Data Dictionary certification, OData `$metadata` document or Universal Property Identifier appears anywhere in Rightmove's surface - RESO is a North American, NAR-driven standard with no UK counterpart, and Rightmove uses its own proprietary ADF/RTDF schema instead.
image: https://media.rightmove.co.uk/assets/shared-assets/favicons/light/favicon.ico
layout: provider
modified: '2026-10-06'
name: Rightmove
nav: Providers
network: true
overview: 'Rightmove publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Property API, and 1 more. Tagged areas include Real Estate, United Kingdom, Property Listings, Property Portal, and PropTech.


  The Rightmove catalog on APIs.io includes 1 Spectral governance ruleset.


  Rightmove''s developer surface includes authentication, changelog, sandbox, documentation, API reference, getting-started guide, signup flow, and 34 more developer resources.'
random_paper: 21
rate_limits:
- limit_count: 0
  name: Rightmove Rate Limits
  slug: rightmove-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Rightmove API Rules
  rule_count: 67
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 4
  slug: rightmove-rules
scopes:
- name: Rightmove Scopes
  scope_count: 1
  slug: rightmove-scopes
  summary_line: 1 scope · implicit
score:
  band: thin
  composite: 36.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.03
  coverage:
    artifact_dirs: 33
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 48.7
    developer_ergonomics: 13.4
    discoverability: 66.1
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 36.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/rightmove/rightmove-2026-08-17T081601.png
security:
- kind: authentication
  name: Rightmove Authentication
  slug: rightmove-authentication
  summary_line: oauth2/mutualTLS · 2 schemes
- kind: domain-security
  name: Rightmove Domain Security
  slug: rightmove-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: Publish or update a commercial property listing
  slug: rightmove-publish-commercial-listing
  url: https://artifacts.apis.io/rightmove/skills/rightmove-publish-commercial-listing.md
- name: Reconcile a branch's commercial listings
  slug: rightmove-reconcile-branch-listings
  url: https://artifacts.apis.io/rightmove/skills/rightmove-reconcile-branch-listings.md
- name: Withdraw or remove a commercial listing
  slug: rightmove-withdraw-commercial-listing
  url: https://artifacts.apis.io/rightmove/skills/rightmove-withdraw-commercial-listing.md
slug: rightmove
tags:
- Real Estate
- United Kingdom
- Property Listings
- Property Portal
- PropTech
- Rentals
- Commercial Real Estate
- Data Feed
website: https://www.rightmove.co.uk/
---
