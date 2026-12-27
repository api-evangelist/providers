---
access_model:
  confidence: low
  gated_conflict: 'x-api-posture: private but 1 published API entry'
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
  score: 26.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Artificial Labs provides partner‑gated insurance underwriting and placement APIs, documented behind a login on docs.artificial.io. No public machine‑readable contract is available.
  name: Artificial Labs API
  slug: artificial-labs-api
artifact_total: 7
common:
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://artificial.io/privacy-policy
- group: operate
  href: https://artifacts.apis.io/artificial-labs/lifecycle/artificial-labs-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/artificial-labs-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/artificial-labs/mcp/artificial-labs-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/artificial-labs-mcp.yml
- group: other
  href: https://artifacts.apis.io/artificial-labs/hosts/artificial-labs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/artificial-labs-hosts.yml
- group: other
  href: https://artifacts.apis.io/artificial-labs/vendors/artificial-labs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/artificial-labs-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://artificial.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.artificial.io/docs-site/
- group: company
  title: ''
  type: About
  url: https://artificial.io/about/
- group: company
  title: ''
  type: Blog
  url: https://artificial.io/company/blog/
- group: operate
  title: ''
  type: Contact
  url: https://artificial.io/contact/
- group: operate
  title: ''
  type: Support
  url: https://artificial.io/contact/
- group: start
  title: ''
  type: Login
  url: https://docs.artificial.io/oauth2/start
- group: auth
  title: ''
  type: Security
  url: https://artificial.io/security/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.artificial.io/
- group: auth
  href: https://artifacts.apis.io/artificial-labs/security/artificial-labs-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/artificial-labs-trust-center.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://artificial.io/website-terms/
- group: other
  title: ''
  type: EULA
  url: https://artificial.io/eula/
- group: company
  title: ''
  type: Careers
  url: https://artificial.io/careers/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/artificial-labs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/artificial-labs
- group: other
  title: ''
  type: OpenIDConnect
  url: https://auth.artificialos.com/.well-known/openid-configuration
- group: auth
  href: https://artifacts.apis.io/artificial-labs/authentication/artificial-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/artificial-labs-authentication.yml
- group: auth
  href: https://artifacts.apis.io/artificial-labs/scopes/artificial-labs-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/artificial-labs-scopes.yml
- group: agent
  href: https://artifacts.apis.io/artificial-labs/well-known/artificial-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/artificial-labs-well-known.yml
- group: design
  href: https://artifacts.apis.io/artificial-labs/conformance/artificial-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/artificial-labs-conformance.yml
- group: auth
  href: https://artifacts.apis.io/artificial-labs/security/artificial-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/artificial-labs-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/artificial-labs/security/artificial-labs-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/artificial-labs-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/artificial-labs/lifecycle/artificial-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/artificial-labs-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/artificial-labs/terms/artificial-labs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/artificial-labs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/artificial-labs/compliance/artificial-labs-compliance.yml
  title: ''
  type: Attestations
  url: compliance/artificial-labs-compliance.yml
- group: other
  href: https://artifacts.apis.io/artificial-labs/eligibility/artificial-labs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/artificial-labs-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/artificial-labs/ai-preferences/artificial-labs-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/artificial-labs-ai-preferences.yml
coverage:
  checked: '2026-12-07'
  detail: Documentation at https://docs.artificial.io redirects to an Auth0 login, preventing public access to any spec.
  evidence:
  - status: 302
    url: https://docs.artificial.io
  reason: auth-required
  state: gated
created: '2026-07-25'
description: 'Artificial Labs is a London-based insurance technology company building algorithmic and digital underwriting software for the specialty and reinsurance market, with the Lloyd''s of London subscription market as its home ground. Founded and headquartered in the City of London at 1-3 Frederick''s Place, and led by co-founders and co-CEOs David King and Johnny Bridges under chairman Martin Reith, the company sells three products to carriers, syndicates, MGAs and wholesale brokers: Smart Underwriting (a configurable lead-and-follow digital underwriting platform with appetite modelling and accept/refer/decline submission triage), Smart Placement (a broker-side placement and distribution platform) and Contract Builder (MRCv3-compliant structured digital contract creation, which powers PPL''s integrated Digital Contract Capability). Named customers and partners include Apollo, PPL, BMS Group, Lockton and McGill and Partners, and the firm is an alumnus of the Lloyd''s Lab accelerator.
  Its API posture is partner-gated and matches the London Market pattern: Artificial talks publicly and often about APIs as the connective tissue between broker PAS, carrier systems and its own platform, and describes real quote-and-bind flows in which risk data is pushed to the Artificial platform via API and a written line and rate are returned via API, but it publishes no public self-serve developer portal, no downloadable OpenAPI or Swagger definition, no public Postman collection and no public API host. api.artificial.io and developer.artificial.io do not resolve in DNS. The product documentation site at docs.artificial.io returns HTTP 200 on its landing page only, which states plainly "To view the documentation, you must sign in"; every product and reference path 302-redirects to an Auth0 authorization-code login at auth.artificialos.com, and docs robots.txt is Disallow all. Its GitHub organization, github.com/artificial-labs, exists but has zero public repositories. Where Artificial
  is genuinely and demonstrably standards-forward is ACORD: it joined the ACORD Solutions Group Licensed Integrator Partner program in October 2023, builds Contract Builder and Smart Placement on a structured data model incorporating MRCv3, ACORD GRLC and the Lloyd''s Core Data Record, validates contracts pre-submission against MRCv3 and ACORD standards, and consumes the ACORD Transcriber API for automated data extraction. That is the honest shape of this record: real, working, standards-aligned insurance APIs that are invisible from outside the contractual relationship.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at docs.artificial.io over HTTP.
  name: Artificial Labs MCP Server
  slug: artificial-labs
modified: '2026-07-25'
name: Artificial Labs
nav: Providers
network: true
overview: 'Artificial Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, United Kingdom, Insurtech, Underwriting, and Reinsurance.


  Artificial Labs'' developer surface includes documentation, engineering blog, support, authentication, and 28 more developer resources.'
random_paper: 31
scopes:
- name: Artificial Labs Scopes
  scope_count: 14
  slug: artificial-labs-scopes
  summary_line: 14 scopes · authorizationCode/clientCredentials
score:
  band: thin
  composite: 27.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.21
      facet: regulatory
      mean: 16.6
      score: 38.0
      weight: 0.15
    base: 24.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.51
  coverage:
    artifact_dirs: 21
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 66.7
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 27.5
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 38.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/artificial-labs/artificial-labs-2026-07-25T201337.png
security:
- kind: authentication
  name: Artificial Labs Authentication
  slug: artificial-labs-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: Artificial Labs Domain Security
  slug: artificial-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Artificial Labs Vulnerability Disclosure
  slug: artificial-labs-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Artificial Labs Trust Center
  slug: artificial-labs-trust-center
  summary_line: ISO 27001
slug: artificial-labs
tags:
- Insurance
- United Kingdom
- Insurtech
- Underwriting
- Reinsurance
- Specialty Insurance
- London Market
- Lloyd's of London
- Brokerage
- Policy Administration
- ACORD
- Algorithmic Underwriting
website: https://artificial.io/
---
