---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: esimoa Agentic Access
  operation_count: 3
  slug: esimoa-com-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://api.esimoa.com
  baseurl_source: declared
  description: The Countries API from esimoa — 1 operation(s) for countries.
  name: esimoa Countries API
  slug: esimoa-com-countries-api
- baseURL: https://api.esimoa.com
  baseurl_source: declared
  description: The Esims API from esimoa — 2 operation(s) for esims.
  name: esimoa Esims API
  slug: esimoa-com-esims-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/esimoa-com/agentic-access/esimoa-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/esimoa-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/esimoa-com/rate-limits/esimoa-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/esimoa-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/esimoa-com/plans/esimoa-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/esimoa-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/esimoa-com/rules/esimoa-com-rules.yml
  title: ''
  type: Spectral
  url: rules/esimoa-com-rules.yml
- group: design
  href: https://artifacts.apis.io/esimoa-com/json-ld/esimoa-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/esimoa-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/esimoa-com/vocabulary/esimoa-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/esimoa-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/esimoa-com/data-model/esimoa-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/esimoa-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/esimoa-com/authentication/esimoa-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/esimoa-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/esimoa-com/errors/esimoa-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/esimoa-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/esimoa-com/conformance/esimoa-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/esimoa-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/esimoa-com/llms/esimoa-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/esimoa-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/esimoa-com/well-known/esimoa-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/esimoa-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/esimoa-com/hosts/esimoa-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/esimoa-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://esimoa.com/en/terms
- group: operate
  title: ''
  type: Support
  url: https://esimoa.com/en/support
- group: start
  title: ''
  type: SignUp
  url: https://esimoa.com/en/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://esimoa.com/en/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://esimoa.com/en/plans
- group: company
  title: ''
  type: Blog
  url: https://esimoa.com/en/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.esimoa.com/en/developers/docs/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://dev.esimoa.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.esimoa.com\
- group: docs
  title: ''
  type: APIReference
  url: https://esimoa.com/en/developers/docs
- group: auth
  href: https://artifacts.apis.io/esimoa-com/security/esimoa-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/esimoa-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://esimoa.com/
created: '2026-11-07'
description: esimoa provides a price comparison platform for eSIM data plans covering over 190 countries, allowing travelers to find, compare and purchase the cheapest eSIM options instantly. The site offers detailed plan information, user reviews, and direct purchase links, aiming to simplify mobile connectivity for international travelers.
image: https://www.esimoa.com/assets/brand/esimoa-social-card.png
json_schemas:
- name: Esim
  property_count: 19
  slug: esimoa-com-esim
jsonld:
- class_count: 1
  name: Esimoa Com Context
  property_count: 19
  slug: esimoa-com-context
layout: provider
modified: '2026-11-07'
name: esimoa
nav: Providers
network: true
overview: 'esimoa publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Countries API and Esims API. Tagged areas include eSIM, Travel, Price Comparison, Mobile Data, and International.


  The esimoa catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  esimoa''s developer surface includes authentication, support, signup flow, pricing, engineering blog, getting-started guide, documentation, and 18 more developer resources.'
plans:
- name: esimoa Plans Pricing
  plan_count: 25
  slug: esimoa-com-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 2
  name: esimoa Rate Limits
  slug: esimoa-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: esimoa API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: esimoa-com-rules
score:
  band: developing
  composite: 50.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 49.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.53
  coverage:
    artifact_dirs: 23
    catalog_earned: 76.2
    catalog_earned_first_party: 20.0
    catalog_gap: 38.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 59.9
    developer_ergonomics: 51.2
    discoverability: 73.2
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: esimoa Authentication
  slug: esimoa-com-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: esimoa Domain Security
  slug: esimoa-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: esimoa-com
tags:
- eSIM
- Travel
- Price Comparison
- Mobile Data
- International
website: https://esimoa.com/
---
