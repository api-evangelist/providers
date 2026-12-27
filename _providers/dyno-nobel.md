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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Dyno Nobel Agentic Access
  operation_count: 16
  slug: dyno-nobel-agentic-access
  summary_line: 16 operations
api_count: 2
apis:
- baseURL: https://www.dynonobel.com
  baseurl_source: spec
  description: The RobotsLandingPage API from Dyno Nobel — 2 operation(s) for robotslandingpage.
  name: Dyno Nobel Robots Landing Page API
  slug: dyno-nobel-robotslandingpage-api
- baseURL: https://www.dynonobel.com
  baseurl_source: spec
  description: The RobotsText API from Dyno Nobel — 1 operation(s) for robotstext.
  name: Dyno Nobel Robots Text API
  slug: dyno-nobel-robotstext-api
- baseURL: https://www.dynonobel.com
  baseurl_source: spec
  conformant_ops: 0
  description: The SearchApi API from Dyno Nobel — 12 operation(s) for searchapi.
  name: Dyno Nobel Search API
  slug: dyno-nobel-searchapi-api
- baseURL: https://www.dynonobel.com
  baseurl_source: spec
  conformant_ops: 0
  description: The SiteManifest API from Dyno Nobel — 1 operation(s) for sitemanifest.
  name: Dyno Nobel Site Manifest API
  slug: dyno-nobel-sitemanifest-api
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/dyno-nobel/agentic-access/dyno-nobel-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dyno-nobel-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/dyno-nobel/rules/dyno-nobel-rules.yml
  title: ''
  type: Spectral
  url: rules/dyno-nobel-rules.yml
- group: design
  href: https://artifacts.apis.io/dyno-nobel/json-ld/dyno-nobel-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dyno-nobel-context.jsonld
- group: design
  href: https://artifacts.apis.io/dyno-nobel/vocabulary/dyno-nobel-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dyno-nobel-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/dyno-nobel/data-model/dyno-nobel-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dyno-nobel-data-model.yml
- group: design
  href: https://artifacts.apis.io/dyno-nobel/conventions/dyno-nobel-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dyno-nobel-conventions.yml
- group: auth
  href: https://artifacts.apis.io/dyno-nobel/security/dyno-nobel-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/dyno-nobel-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/dyno-nobel/conformance/dyno-nobel-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dyno-nobel-conformance.yml
- group: other
  href: https://artifacts.apis.io/dyno-nobel/overlays/dyno-nobel-search-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dyno-nobel-search-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/dyno-nobel/well-known/dyno-nobel-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dyno-nobel-security.txt
- group: auth
  href: https://artifacts.apis.io/dyno-nobel/well-known/dyno-nobel-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dyno-nobel-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/dyno-nobel/well-known/dyno-nobel-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dyno-nobel-well-known.yml
- group: other
  href: https://artifacts.apis.io/dyno-nobel/hosts/dyno-nobel-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dyno-nobel-hosts.yml
- group: other
  href: https://artifacts.apis.io/dyno-nobel/vendors/dyno-nobel-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dyno-nobel-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.dynonobel.com/
- group: auth
  href: https://artifacts.apis.io/dyno-nobel/security/dyno-nobel-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dyno-nobel-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dyno-nobel/security/dyno-nobel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dyno-nobel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dynonobel.com/
- group: company
  title: ''
  type: Blog
  url: https://www.dynonobel.com/news-and-media/news/
- group: operate
  title: ''
  type: Support
  url: https://www.dynonobel.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dynonobel.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dynonobel.com/privacy-policy/
- group: company
  title: ''
  type: Careers
  url: https://www.dynonobel.com/careers/
- group: company
  title: ''
  type: InvestorRelations
  url: https://investors.dynonobel.com.au/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/mydynonobel
- group: commercial
  href: https://artifacts.apis.io/dyno-nobel/terms/dyno-nobel-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dyno-nobel-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dyno-nobel/privacy/dyno-nobel-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dyno-nobel-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dyno-nobel/eligibility/dyno-nobel-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dyno-nobel-eligibility.yml
created: '2026-10-21'
description: Dyno Nobel describes itself as a global leader in commercial explosives, delivering performance through practical innovation for mining, quarrying and industrial customers. Its site (www.dynonobel.com) covers explosives products such as initiation systems (Ranger electronic initiation) and bulk technology (Differential Energy), services such as DynoConsult, case studies, safety and sustainability, careers, and a newsroom; the company has moved its global headquarters to Queensland, Australia, and runs an investor centre at investors.dynonobel.com.au. No public developer API documentation was found on its own hosts; dev.dynonobel.com is a noindex staging mirror of the marketing site. Surfaced via the API Evangelist harvest backlog (australia-apidays-2026).
image: https://www.dynonobel.com/globalassets/dyno-nobel-shared-assets/image-library/logos/dynonobel_logostacked-blue.png
json_schemas:
- name: DocumentSearchResult
  property_count: 3
  slug: dyno-nobel-document-search-result
- name: DynoNobelProductHubSearchResult
  property_count: 2
  slug: dyno-nobel-dyno-nobel-product-hub-search-result
- name: ExtendedResourceHubSearchResult
  property_count: 2
  slug: dyno-nobel-extended-resource-hub-search-result
- name: GlobalSearchResult
  property_count: 3
  slug: dyno-nobel-global-search-result
- name: IPFLocationSearchResult
  property_count: 3
  slug: dyno-nobel-ipflocation-search-result
- name: TeamMemberSearchResult
  property_count: 3
  slug: dyno-nobel-team-member-search-result
jsonld:
- class_count: 40
  name: Dyno Nobel Context
  property_count: 65
  slug: dyno-nobel-context
layout: provider
modified: '2026-10-21'
name: Dyno Nobel
nav: Providers
network: true
overview: 'Dyno Nobel publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Robots Landing Page API, Robots Text API, Search API, and 1 more. Tagged areas include Company, Explosives, Mining, Industrial Manufacturing, and Blasting.


  The Dyno Nobel catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Dyno Nobel''s developer surface includes documentation, engineering blog, support, YouTube channel, and 24 more developer resources.'
plans:
- name: Dyno Nobel Plans Pricing
  plan_count: 0
  slug: dyno-nobel-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: Dyno Nobel Rate Limits
  slug: dyno-nobel-rate-limits
rules:
- authorship: generated
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: Dyno Nobel API Rules
  rule_count: 6
  severity_counts:
    error: 4
    hint: 0
    info: 1
    warn: 1
  slug: dyno-nobel-rules
score:
  band: thin
  composite: 35.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 33.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.18
  coverage:
    artifact_dirs: 27
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 56.0
    developer_ergonomics: 16.3
    discoverability: 67.9
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/dyno-nobel/dyno-nobel-2026-11-03T131147.png
security:
- kind: authentication
  name: Dyno Nobel Authentication
  slug: dyno-nobel-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Dyno Nobel Domain Security
  slug: dyno-nobel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Dyno Nobel Vulnerability Disclosure
  slug: dyno-nobel-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: dyno-nobel
tags:
- Company
- Explosives
- Mining
- Industrial Manufacturing
- Blasting
- Australia
website: https://www.dynonobel.com/
---
