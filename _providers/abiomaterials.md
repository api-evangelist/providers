---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 10.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: A live, anonymous, agent-callable WebMCP surface served from the North American storefront and discovered through the site's RFC 9727 api-catalog. Six tools with JSON Schema inputs expose site identit
  name: ABio Materials WebMCP Tools
  slug: abio-materials-webmcp-tools
- description: 'The public WordPress REST API (wp-json) of the A-Bio Materials website at a-biousa.com: the route index of the site''s content management system, catalogued as one site surface rather than as separate '
  name: A-Bio Materials Website (WordPress REST)
  slug: a-biousa-com-website-wordpress-rest
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/abiomaterials/security/abiomaterials-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/abiomaterials-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://a-bio.co.kr/
- group: company
  title: ''
  type: Blog
  url: https://a-biousa.com/blogs/
- group: operate
  title: ''
  type: Support
  url: https://a-biousa.com/contact-us/
- group: start
  title: ''
  type: Login
  url: https://a-biousa.com/user-login/
- group: commercial
  title: ''
  type: Pricing
  url: https://a-biousa.com/shop/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://a-biousa.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://a-biousa.com/privacy-policy/
- group: agent
  href: https://artifacts.apis.io/abiomaterials/well-known/abiomaterials-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/abiomaterials-well-known.yml
- group: agent
  href: https://artifacts.apis.io/abiomaterials/mcp/abiomaterials-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/abiomaterials-mcp.yml
- group: build
  href: https://artifacts.apis.io/abiomaterials/mcp/abiomaterials-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/abiomaterials-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/abiomaterials/llms/abiomaterials-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/abiomaterials-llms.txt
- group: design
  href: https://artifacts.apis.io/abiomaterials/conformance/abiomaterials-conformance.yml
  title: ''
  type: Conformance
  url: conformance/abiomaterials-conformance.yml
- group: design
  href: https://artifacts.apis.io/abiomaterials/errors/abiomaterials-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/abiomaterials-error-codes.yml
- group: design
  href: https://artifacts.apis.io/abiomaterials/conventions/abiomaterials-conventions.yml
  title: ''
  type: Conventions
  url: conventions/abiomaterials-conventions.yml
- group: design
  href: https://artifacts.apis.io/abiomaterials/data-model/abiomaterials-data-model.yml
  title: ''
  type: DataModel
  url: data-model/abiomaterials-data-model.yml
- group: design
  href: https://artifacts.apis.io/abiomaterials/lifecycle/abiomaterials-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/abiomaterials-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/abiomaterials/plans/abiomaterials-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/abiomaterials-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/abiomaterials/rate-limits/abiomaterials-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/abiomaterials-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/abiomaterials/packages/abiomaterials-packages.yml
  title: ''
  type: Packages
  url: packages/abiomaterials-packages.yml
- group: commercial
  href: https://artifacts.apis.io/abiomaterials/terms/abiomaterials-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/abiomaterials-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/abiomaterials/privacy/abiomaterials-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/abiomaterials-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/abiomaterials/eligibility/abiomaterials-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/abiomaterials-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/abiomaterials/data-license/abiomaterials-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/abiomaterials-data-license.yml
created: '2026-09-06'
description: A-Bio Materials Co., Ltd. (에이바이오머티리얼즈) is a South Korean life-science company, founded in 2020 and led by founder and CEO Sijun Park, that develops and manufactures exosome-derived bioactive materials for cosmetics, aesthetics and medical devices. It produces plant-, human- and microbial-derived exosome formulations and PDRN raw materials through its own Exo-traction, Celltivation and Escentraction purification and cultivation processes, supplying skincare and medical-device manufacturers with ingredients for cell signalling, inflammation reduction, collagen synthesis and tissue regeneration. Its North American arm, ABio materials USA Inc. of Tustin, California, is the official importer and distributor for the region and operates the company's English-language storefront. A-Bio Materials runs no developer programme and publishes no API specification; the machine-readable surfaces recorded in this profile are the WordPress, WooCommerce and WebMCP endpoints its North American
  storefront serves.
image: https://a-biousa.com/storage/2026/01/social-share-by-a-bio-usa-materials-in-tustin-ca.png
layout: provider
mcp_servers:
- description: ABio materials USA Inc. serves a live, anonymous, agent-callable WebMCP surface from its WordPress storefront at a-biousa.com. It was discovered through the RFC 9727 catalog at https://a-biousa.com/.w
  name: Abiomaterials WebMCP tool surface
  slug: abiomaterials-webmcp-tool-surface
modified: '2026-09-06'
name: A-Bio Materials
nav: Providers
network: true
overview: 'A-Bio Materials is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biomaterials, Life Sciences, Cosmetics, and Medical Devices.


  A-Bio Materials'' developer surface includes engineering blog, support, pricing, and 21 more developer resources.'
plans:
- name: A-Bio Materials Plans Pricing
  plan_count: 0
  slug: abiomaterials-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: A-Bio Materials Rate Limits
  slug: abiomaterials-rate-limits
score:
  band: emerging
  composite: 22.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.22
      facet: regulatory
      mean: 12.1
      score: 10.6
      weight: 0.15
    base: 22.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.0
  coverage:
    artifact_dirs: 21
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 70.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 22.0
  provenance:
    conformance: first-party
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/abiomaterials/abiomaterials-2026-10-11T092422.png
security:
- kind: authentication
  name: A-Bio Materials Authentication
  slug: abiomaterials-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: A-Bio Materials Domain Security
  slug: abiomaterials-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: abiomaterials
tags:
- Company
- Biomaterials
- Life Sciences
- Cosmetics
- Medical Devices
- Exosomes
- Manufacturing
- E-Commerce
- South Korea
website: https://a-bio.co.kr/
---
