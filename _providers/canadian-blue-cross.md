---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - tag:No Public API
  - description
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
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 13.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/canadian-blue-cross/security/canadian-blue-cross-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/canadian-blue-cross-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bluecross.ca/
- group: company
  title: ''
  type: About
  url: https://www.bluecross.ca/about/
- group: operate
  title: ''
  type: Contact
  url: https://www.bluecross.ca/contact/
- group: company
  title: ''
  type: News
  url: https://www.bluecross.ca/news/
- group: company
  title: Association news and articles
  type: Blog
  url: https://www.bluecross.ca/news/
- group: company
  title: WordPress RSS feed (HTTP 200, application/rss+xml)
  type: BlogRSS
  url: https://www.bluecross.ca/feed/
- group: operate
  title: Regional office contact directory — the only published support channel
  type: Support
  url: https://www.bluecross.ca/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bluecross.ca/terms-of-use-privacy/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bluecross.ca/terms-of-use-privacy/
- group: other
  title: ''
  type: Accessibility
  url: https://www.bluecross.ca/accessibility/
- group: company
  title: ''
  type: Careers
  url: https://www.bluecross.ca/careers/
- group: other
  title: ''
  type: Sitemap
  url: https://www.bluecross.ca/sitemap_index.xml
- group: start
  title: Member sign-in and claims entry point (authenticated, per member plan)
  type: Login
  url: https://www.bluecross.ca/memberweb/
- group: agent
  href: https://artifacts.apis.io/canadian-blue-cross/well-known/canadian-blue-cross-well-known.yml
  title: /.well-known/ discovery index across the association site and six member-plan hosts
  type: WellKnown
  url: well-known/canadian-blue-cross-well-known.yml
- group: auth
  href: https://artifacts.apis.io/canadian-blue-cross/authentication/canadian-blue-cross-authentication.yml
  title: Authentication profile — OIDC/OAuth2 member sign-in (Pacific Blue Cross); no public API auth
  type: Authentication
  url: authentication/canadian-blue-cross-authentication.yml
- group: auth
  href: https://artifacts.apis.io/canadian-blue-cross/scopes/canadian-blue-cross-scopes.yml
  title: Published OAuth scopes (openid, offline_access) from the Pacific Blue Cross discovery document
  type: OAuthScopes
  url: scopes/canadian-blue-cross-scopes.yml
- group: design
  href: https://artifacts.apis.io/canadian-blue-cross/errors/canadian-blue-cross-problem-types.yml
  title: Problem types observed live (RFC 9457 problem+json and RFC 6749 OAuth errors)
  type: ErrorCatalog
  url: errors/canadian-blue-cross-problem-types.yml
- group: design
  href: https://artifacts.apis.io/canadian-blue-cross/conformance/canadian-blue-cross-conformance.yml
  title: Standards conformance assessed from live probes and discovery documents
  type: Conformance
  url: conformance/canadian-blue-cross-conformance.yml
- group: design
  href: https://artifacts.apis.io/canadian-blue-cross/conventions/canadian-blue-cross-conventions.yml
  title: Cross-cutting HTTP semantics observed on the federation's public surfaces
  type: Conventions
  url: conventions/canadian-blue-cross-conventions.yml
- group: agent
  href: https://artifacts.apis.io/canadian-blue-cross/llms/canadian-blue-cross-llms.txt
  title: Generated llms.txt — the provider publishes none
  type: LLMsTxt
  url: llms/canadian-blue-cross-llms.txt
- group: other
  href: https://artifacts.apis.io/canadian-blue-cross/review.yml
  title: ''
  type: Review
  url: review.yml
- group: commercial
  href: https://artifacts.apis.io/canadian-blue-cross/terms/canadian-blue-cross-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/canadian-blue-cross-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/canadian-blue-cross/privacy/canadian-blue-cross-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/canadian-blue-cross-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/canadian-blue-cross/data-license/canadian-blue-cross-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/canadian-blue-cross-data-license.yml
created: '2026-07-25'
description: 'Blue Cross Canada (bluecross.ca) is the national consumer-facing brand of the Canadian Association of Blue Cross Plans, the association that owns the Blue Cross trademark in Canada and coordinates a federation of independent, largely not-for-profit regional Blue Cross plans — Alberta Blue Cross, Pacific Blue Cross, Manitoba Blue Cross, Saskatchewan Blue Cross, Ontario and Quebec Blue Cross (Canassurance), and Medavie Blue Cross. Operating in Canada since 1938, the federation covers roughly eight million Canadians a year across supplementary health and dental benefits, group and employee benefits, retiree plans, travel medical insurance, and term life and critical illness cover, and several member plans also administer public health programs on behalf of provincial and federal governments. Its API posture is partner-gated and effectively non-existent as a public surface: bluecross.ca is a WordPress marketing and region-routing site with no developer portal, no API reference,
  and no published OpenAPI, and the developer/developers/docs/api subdomains do not resolve at all. Members, plan sponsors, brokers, and health-care providers integrate through authenticated member portals, mobile apps, group-benefit employer portals, and third-party health-claim rails rather than through any self-serve API. Canada offers no forcing function that would change this — OSFI supervises prudentially, the provinces (FSRA, AMF) regulate market conduct, there is no open-insurance mandate, and Consumer-Driven Banking explicitly excludes insurance.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-25'
name: Blue Cross Canada
nav: Providers
network: true
overview: 'Blue Cross Canada is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Canada, Health Insurance, Dental Benefits, and Travel Insurance.


  Blue Cross Canada''s developer surface includes product news, engineering blog, support, authentication, and 21 more developer resources.'
random_paper: 3
scopes:
- name: Blue Cross Canada Scopes
  scope_count: 2
  slug: canadian-blue-cross-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: emerging
  composite: 20.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.51
      facet: regulatory
      mean: 16.6
      score: 26.7
      weight: 0.15
    base: 18.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.08
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 20.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/canadian-blue-cross/canadian-blue-cross-2026-10-11T183811.png
security:
- kind: authentication
  name: Blue Cross Canada Authentication
  slug: canadian-blue-cross-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Blue Cross Canada Domain Security
  slug: canadian-blue-cross-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: canadian-blue-cross
tags:
- Insurance
- Canada
- Health Insurance
- Dental Benefits
- Travel Insurance
- Life Insurance
- Employee Benefits
- Group Benefits
- Claims
- Carrier
- Associations
website: https://www.bluecross.ca/
---
