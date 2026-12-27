---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - tag:Partner Gated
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
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Steadfast Group Agentic Access
  operation_count: 2
  slug: steadfast-group-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- description: Steadfast Group's Okta-hosted OpenID Connect provider, issuer https://idp.steadfast.com.au. It fronts the credentialed broker portal used by the Steadfast Network's 414 brokerages and, by inference fr
  name: Steadfast Identity (OpenID Connect)
  slug: identity
- baseURL: https://floodrisktracker.steadfast.com.au
  baseurl_source: declared
  conformant_ops: 1
  description: Australian address resolution against G-NAF identifiers.
  name: Steadfast Group Address API
  slug: steadfast-group-address-api
- baseURL: https://floodrisktracker.steadfast.com.au
  baseurl_source: declared
  conformant_ops: 1
  description: Natural-catastrophe flood risk layers for a resolved address.
  name: Steadfast Group Risk API
  slug: steadfast-group-risk-api
artifact_total: 10
collections:
- collection_type: open
  name: Steadfast Flood Risk Tracker API
  slug: open-steadfast-group-flood-risk-tracker
common:
- group: other
  href: https://artifacts.apis.io/steadfast-group/overlays/steadfast-group-flood-risk-tracker-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/steadfast-group-flood-risk-tracker-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/steadfast-group/mcp/steadfast-group-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/steadfast-group-mcp.yml
- group: agent
  href: https://artifacts.apis.io/steadfast-group/skills/steadfast-group-flood-risk-lookup.md
  title: ''
  type: AgentSkill
  url: skills/steadfast-group-flood-risk-lookup.md
- group: agent
  href: https://artifacts.apis.io/steadfast-group/agentic-access/steadfast-group-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/steadfast-group-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/steadfast-group/security/steadfast-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/steadfast-group-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.steadfast.com.au/
- group: company
  title: ''
  type: About
  url: https://www.steadfast.com.au/about-us/
- group: other
  title: ''
  type: BoardAndManagement
  url: https://www.steadfast.com.au/about-us/board-and-management/
- group: company
  title: ''
  type: InvestorRelations
  url: https://investor.steadfast.com.au/investor-centre/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/steadfast-group-limited/
- group: company
  title: ''
  type: Blog
  url: https://www.steadfast.com.au/well-covered/
- group: operate
  title: ''
  type: Contact
  url: https://www.steadfast.com.au/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.steadfast.com.au/privacy-policy/
- group: commercial
  title: ''
  type: Legal
  url: https://www.steadfast.com.au/legal/
- group: build
  title: ''
  type: CodeOfPractice
  url: https://www.steadfast.com.au/codes-of-practice/
- group: start
  title: Steadfast Broker Login - credentialed broker portal (login wall, not a developer portal)
  type: PartnerPortal
  url: https://broker.steadfast.com.au/
- group: company
  title: Steadfast Underwriting Agencies
  type: Website
  url: https://steadfastagencies.com.au/
- group: company
  title: Steadfast Life
  type: Website
  url: https://www.steadfastlife.com.au/
- group: company
  title: Steadfast New Zealand
  type: Website
  url: https://www.steadfastnz.nz/
- group: company
  title: Steadfast Singapore
  type: Website
  url: https://www.steadfast.com.sg/
- group: build
  title: Steadfast Flood Risk Tracker - public web tool; its undocumented JSON API is captured in openapi/
  type: Tool
  url: https://floodrisktracker.steadfast.com.au/
- group: operate
  title: Contact Steadfast - the only support channel; there is no developer support surface
  type: Support
  url: https://www.steadfast.com.au/contact-us/
- group: commercial
  title: Website legal terms and disclaimer (Steadfast Group Limited ABN 98 073 659 677)
  type: TermsOfService
  url: https://www.steadfast.com.au/legal/
- group: company
  title: ''
  type: Careers
  url: https://www.steadfast.com.au/about-us/careers/
- group: other
  title: Find an insurance broker in the Steadfast Network
  type: FindABroker
  url: https://www.steadfast.com.au/find-an-insurance-broker
- group: agent
  href: https://artifacts.apis.io/steadfast-group/well-known/steadfast-group-well-known.yml
  title: Every /.well-known/ probe across the Steadfast estate, with HTTP status
  type: WellKnown
  url: well-known/steadfast-group-well-known.yml
- group: other
  href: https://artifacts.apis.io/steadfast-group/well-known/steadfast-group-openid-configuration.json
  title: OpenID Connect discovery document for idp.steadfast.com.au (harvested verbatim)
  type: OpenIDConnect
  url: well-known/steadfast-group-openid-configuration.json
- group: auth
  href: https://artifacts.apis.io/steadfast-group/authentication/steadfast-group-authentication.yml
  title: ''
  type: Authentication
  url: authentication/steadfast-group-authentication.yml
- group: auth
  href: https://artifacts.apis.io/steadfast-group/scopes/steadfast-group-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/steadfast-group-scopes.yml
- group: design
  href: https://artifacts.apis.io/steadfast-group/conventions/steadfast-group-conventions.yml
  title: ''
  type: Conventions
  url: conventions/steadfast-group-conventions.yml
- group: design
  href: https://artifacts.apis.io/steadfast-group/conformance/steadfast-group-conformance.yml
  title: ''
  type: Conformance
  url: conformance/steadfast-group-conformance.yml
- group: design
  href: https://artifacts.apis.io/steadfast-group/lifecycle/steadfast-group-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/steadfast-group-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/steadfast-group/errors/steadfast-group-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/steadfast-group-problem-types.yml
- group: design
  href: https://artifacts.apis.io/steadfast-group/data-model/steadfast-group-data-model.yml
  title: ''
  type: DataModel
  url: data-model/steadfast-group-data-model.yml
- group: build
  href: https://artifacts.apis.io/steadfast-group/packages/steadfast-group-packages.yml
  title: No first-party client libraries exist - registries searched, homonym traps recorded
  type: Packages
  url: packages/steadfast-group-packages.yml
- group: agent
  href: https://artifacts.apis.io/steadfast-group/llms/steadfast-group-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/steadfast-group-llms.txt
- group: agent
  href: https://artifacts.apis.io/steadfast-group/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/steadfast-group/terms/steadfast-group-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/steadfast-group-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/steadfast-group/privacy/steadfast-group-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/steadfast-group-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/steadfast-group/eligibility/steadfast-group-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/steadfast-group-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/steadfast-group/ai-preferences/steadfast-group-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/steadfast-group-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/steadfast-group/data-license/steadfast-group-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/steadfast-group-data-license.yml
created: '2026-07-25'
description: 'Steadfast Group Limited (ASX:SDF) is the largest general insurance broker network and the largest group of insurance underwriting agencies in Australasia, headquartered in Sydney, Australia. It is a broker-intermediary rather than a risk carrier: the Steadfast Network comprises 414 independent brokerages placing approximately $12.7 billion in gross written premium, alongside 31 underwriting agencies writing roughly 100 products across business pack, liability, professional indemnity, cyber, construction, marine, aviation, farm, strata, motor and home and contents lines, plus complementary businesses covering premium funding (IQumulate), life insurance, workplace risk, legal and compliance. Its trading technology is the Steadfast Client Trading Platform (SCTP), launched in 2009, which lets network brokers send one question set to a panel of insurers for instant comparative quotes and which transacted over $1.5 billion in GWP in CY25 across 9 insurer lines and 23 connected partners;
  SCTP and the INSIGHT policy management platform are being consolidated into a broader "Steadfast Apps" broking platform. API posture, recorded honestly - Steadfast Group publishes NO developer portal, NO API documentation and NO specification of any kind, and a full crawl of all 311 pages in the public sitemap returned zero references to a developer portal, REST API, OpenAPI or Swagger. Two genuinely machine-readable surfaces nonetheless exist and neither is announced anywhere. The consumer Flood Risk Tracker is backed by a public, anonymous, undocumented JSON API that resolves Australian addresses against the national G-NAF dataset and returns Swiss Re river-flood and storm-surge risk layers, returning RFC 9457 problem details and advertising api-supported-versions 1.0; the OpenAPI in this record was derived from the tool''s own client JavaScript and from live probes. Separately, idp.steadfast.com.au is an Okta-hosted OpenID Connect provider publishing a complete anonymous discovery document
  with PKCE S256 and DPoP, though client registration is commercially gated. The commercial surfaces remain closed: broker.steadfast.com.au is a credentialed broker login wall, and api.steadfast.com.au and api-sf.steadfast.com.au are live but undocumented hosts returning HTTP 403 at the root. Insurer and partner connectivity into SCTP is arranged commercially, not through self-serve onboarding. The company''s most notable standards signal is governance rather than implementation: founder, Managing Director and CEO Robert B. Kelly AM is Chair of the ACORD Board in New York, though no ACORD, AL3, ACORD XML or NGDS implementation detail is published anywhere on the public site. Australia has the legal machinery for open insurance but no live obligation - the Consumer Data Right was designated to extend to general insurance and then deferred, so no regulatory forcing function pushes a broker network of this scale toward a public API.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-25'
name: Steadfast Group
nav: Providers
network: true
overview: 'Steadfast Group publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Address API, Risk API, and 1 more. Tagged areas include Insurance, Australia, Brokerage, Insurance Broker Network, and General Insurance.


  The Steadfast Group catalog on APIs.io includes 1 Spectral governance ruleset.


  Steadfast Group''s developer surface includes engineering blog, legal docs, tooling, support, authentication, and 37 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Steadfast Group API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: steadfast-group-rules
scopes:
- name: Steadfast Group Scopes
  scope_count: 7
  slug: steadfast-group-scopes
  summary_line: 7 scopes · authorizationCode/implicit/deviceCode/password
score:
  band: thin
  composite: 32.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 16.6
      score: 27.2
      weight: 0.15
    base: 30.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.11
  coverage:
    artifact_dirs: 30
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 65.2
    contract_governance: 18.2
    contract_quality: 18.5
    developer_ergonomics: 20.3
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    - new-zealand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 32.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 100.0
      total: 2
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
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/steadfast-group/steadfast-group-2026-09-02T160824.png
security:
- kind: authentication
  name: Steadfast Group Authentication
  slug: steadfast-group-authentication
  summary_line: none/openIdConnect/oauth2 · 2 schemes
- kind: domain-security
  name: Steadfast Group Domain Security
  slug: steadfast-group-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: steadfast-flood-risk-lookup
  slug: steadfast-group-flood-risk-lookup
  url: https://artifacts.apis.io/steadfast-group/skills/steadfast-group-flood-risk-lookup.md
slug: steadfast-group
tags:
- Insurance
- Australia
- Brokerage
- Insurance Broker Network
- General Insurance
- Property and Casualty
- Underwriting Agency
- Agency Management
- ACORD
- New Zealand
website: https://www.steadfast.com.au/
---
