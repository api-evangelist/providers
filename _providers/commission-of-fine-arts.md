---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    error_semantics: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/commission-of-fine-arts/security/commission-of-fine-arts-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/commission-of-fine-arts-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/commission-of-fine-arts/security/commission-of-fine-arts-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/commission-of-fine-arts-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.cfa.gov/vulnerability-disclosure-policy
- group: agent
  href: https://artifacts.apis.io/commission-of-fine-arts/llms/commission-of-fine-arts-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/commission-of-fine-arts-llms.txt
- group: commercial
  href: https://artifacts.apis.io/commission-of-fine-arts/plans/commission-of-fine-arts-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/commission-of-fine-arts-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/commission-of-fine-arts/rate-limits/commission-of-fine-arts-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/commission-of-fine-arts-rate-limits.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/u-s-commission-of-fine-arts
- group: company
  title: ''
  type: Website
  url: https://www.cfa.gov
- group: other
  title: ''
  type: ProjectSearch
  url: https://www.cfa.gov/records-research/project-search
- group: other
  title: ''
  type: RecordsResearch
  url: https://www.cfa.gov/records-research
- group: other
  title: ''
  type: MeetingsAndAgendas
  url: https://www.cfa.gov/upcoming-meetings
- group: other
  title: ''
  type: OldGeorgetownBoard
  url: https://www.cfa.gov/project-review/old-georgetown
- group: other
  title: ''
  type: AccessingRecords
  url: https://www.cfa.gov/records-research/accessing-our-records
- group: operate
  title: ''
  type: ContactUs
  url: https://www.cfa.gov/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cfa.gov/website-policies
- group: company
  title: ''
  type: Blog
  url: https://www.cfa.gov/about-cfa/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.cfa.gov/rss/blog.xml
- group: other
  href: https://artifacts.apis.io/commission-of-fine-arts/privacy/commission-of-fine-arts-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/commission-of-fine-arts-privacy-policy.yml
coverage:
  checked: '2026-09-05'
  detail: The CFA runs one Drupal 10 site whose ~19,500 project records are served only as HTML through a Search API view — /jsonapi, /api, /openapi.json, /data.json and /llms.txt all 404, no api./data./developer. subdomain resolves in DNS, and the agency has no developer portal, SDK or webhook surface of any kind.
  evidence:
  - status: 404
    url: https://www.cfa.gov/jsonapi
  - status: 404
    url: https://www.cfa.gov/openapi.json
  - status: 404
    url: https://www.cfa.gov/developer
  - status: 404
    url: https://www.cfa.gov/.well-known/api-catalog
  - status: 200
    url: https://www.cfa.gov/records-research/project-search
  reason: no-developer-program
  state: none
created: '2024-12-03'
description: The U.S. Commission of Fine Arts (CFA) is an independent federal agency established in 1910 that has review authority over the design and aesthetics of construction within Washington, D.C., and over coins, medals, and Federal commemorative works. The CFA also appoints the Old Georgetown Board which conducts design review for projects in the Georgetown Historic District. As of September 2026 the CFA publishes no public developer API, no OpenAPI specification and no developer program. Its roughly 19,500 project records are reachable only through a server-rendered Drupal Search API view at cfa.gov/records-research/project-search and through the records-and-research request process. The only machine-readable surfaces the agency serves are a sitemap.xml, a robots.txt and three RSS 2.0 feeds (blog, news, meetings). The CFA does publish a CISA-aligned Vulnerability Disclosure Policy with a security@cfa.gov contact and stated 3/7/90-day response targets.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/commission-of-fine-arts.png
layout: provider
modified: '2026-09-05'
name: Commission of Fine Arts
nav: Providers
network: true
overview: 'Commission of Fine Arts is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Architecture, Arts, Design Review, Federal Government, and WashingtonDC.


  Commission of Fine Arts'' developer surface includes engineering blog and 17 more developer resources.'
plans:
- name: Commission of Fine Arts Plans Pricing
  plan_count: 0
  slug: commission-of-fine-arts-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Commission of Fine Arts Rate Limits
  slug: commission-of-fine-arts-rate-limits
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.9
      facet: regulatory
      mean: 13.3
      score: 19.3
      weight: 0.15
    base: 9.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.98
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/commission-of-fine-arts/commission-of-fine-arts-2026-06-20T174817.png
security:
- kind: domain-security
  name: Commission of Fine Arts Domain Security
  slug: commission-of-fine-arts-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Commission of Fine Arts Vulnerability Disclosure
  slug: commission-of-fine-arts-vulnerability-disclosure
  summary_line: contact published
slug: commission-of-fine-arts
tags:
- Architecture
- Arts
- Design Review
- Federal Government
- WashingtonDC
website: https://www.cfa.gov
---
