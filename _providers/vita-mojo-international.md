---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    event_surface_described: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
asyncapis:
- description: ''
  name: Vita Mojo International Epos Webhooks
  slug: vita-mojo-international-epos-webhooks
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.vitamojo.com/feed/
- group: auth
  href: https://artifacts.apis.io/vita-mojo-international/security/vita-mojo-international-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vita-mojo-international-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vitamojo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.vitamojo.com/documentation/
- group: operate
  title: ''
  type: Support
  url: https://support.vitamojo.com/hc/en-gb
- group: company
  title: ''
  type: Blog
  url: https://www.vitamojo.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vita-mojo
- group: commercial
  title: ''
  type: Pricing
  url: https://www.vitamojo.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://vmos2.vmos.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vitamojo.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vitamojo.com/privacy-policy/
- group: build
  title: ''
  type: Integrations
  url: https://www.vitamojo.com/integration-partners-for-qsr/
- group: company
  title: ''
  type: Careers
  url: https://www.vitamojo.com/careers/
- group: build
  href: https://artifacts.apis.io/vita-mojo-international/packages/vita-mojo-international-packages.yml
  title: ''
  type: Packages
  url: packages/vita-mojo-international-packages.yml
- group: build
  href: https://artifacts.apis.io/vita-mojo-international/packages/vita-mojo-international-packages.yml
  title: ''
  type: SDKs
  url: packages/vita-mojo-international-packages.yml
- group: agent
  href: https://artifacts.apis.io/vita-mojo-international/llms/vita-mojo-international-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vita-mojo-international-llms.txt
- group: design
  href: https://artifacts.apis.io/vita-mojo-international/conformance/vita-mojo-international-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vita-mojo-international-conformance.yml
- group: design
  href: https://artifacts.apis.io/vita-mojo-international/asyncapi/vita-mojo-international-epos-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/vita-mojo-international-epos-webhooks.yml
- group: other
  href: https://artifacts.apis.io/vita-mojo-international/privacy/vita-mojo-international-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vita-mojo-international-privacy-policy.yml
created: '2026-07-17'
description: Vita Mojo International is a London-based hospitality technology company behind VMOS, an end-to-end order management system for quick-service restaurants that unifies point of sale, self-service kiosks, digital ordering, click-and-collect, kitchen management, menu management, loyalty, and data analytics (including the Scout AI analyst). Launched in 2015 and backed by Battery Ventures, Vita Mojo powers 3,100+ locations for brands such as Subway, GAIL's, LEON, Honest Burgers, and YO!, primarily in the UK and Netherlands. Its integration surface is partner-oriented, with a partner-gated Reporting API, an EPOS Connector that delivers VMOS orders via webhooks in supported formats, and a catalog of technology partner integrations; first-party JavaScript libraries are published publicly on npm under the @vita-mojo scope.
image: https://avatars.githubusercontent.com/u/48916872?v=4
layout: provider
modified: '2026-10-06'
name: Vita Mojo International
nav: Providers
network: true
overview: 'Vita Mojo International is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hospitality, Restaurant, Point-of-Sale, and Digital Ordering.


  The Vita Mojo International catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Vita Mojo International''s developer surface includes documentation, support, engineering blog, pricing, and 15 more developer resources.'
random_paper: 3
score:
  band: thin
  composite: 29.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 15.1
      score: 9.4
      weight: 0.15
    base: 30.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.21
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 23.3
    discoverability: 55.4
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 29.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vita-mojo-international/vita-mojo-international-2026-09-02T170105.png
security:
- kind: domain-security
  name: Vita Mojo International Domain Security
  slug: vita-mojo-international-domain-security
  summary_line: TLSv1.3 · DMARC
slug: vita-mojo-international
tags:
- Company
- Hospitality
- Restaurant
- Point-of-Sale
- Digital Ordering
- Kitchen Management
- Order Management
- Loyalty
- Quick Service Restaurant
website: https://www.vitamojo.com/
---
