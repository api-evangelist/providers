---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - finops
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
api_count: 1
apis:
- description: 'Anixter (now part of Wesco International) provides B2B eCommerce integration services including EDI (Electronic Data Interchange) for purchase orders, invoices, and shipping notices, punchout catalog '
  name: Anixter eCommerce Integration API
  slug: anixter-ecommerce-integration-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/anixter-international/finops/anixter-international-finops.yml
  title: ''
  type: FinOps
  url: finops/anixter-international-finops.yml
- group: other
  title: Wesco International
  type: ParentCompany
  url: https://apis.io/providers/wesco-international/
- group: auth
  href: https://artifacts.apis.io/anixter-international/security/anixter-international-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anixter-international-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wescoanixter
- group: company
  title: Anixter Website (now Wesco)
  type: Website
  url: https://www.anixter.com/en_us.html
- group: company
  title: Wesco International Website
  type: Website
  url: https://www.wesco.com/
- group: docs
  title: Digital Integrations
  type: Documentation
  url: https://www.anixter.com/en_us/services-and-solutions/supply-chain-services/ecommerce/integrations.html
- group: start
  title: eCommerce Solutions
  type: Portal
  url: https://www.anixter.com/en_us/services-and-solutions/supply-chain-services/ecommerce.html
- group: other
  title: Wesco Anixter Brand Announcement
  type: Announcement
  url: https://www.wesco.com/us/en/our-company/news-and-insights/press-releases/new-wesco-anixter-brand-underscores-commitment-to-innovation.html
- group: other
  title: Wesco Anixter Merger Completion
  type: Announcement
  url: https://www.anixter.com/en_mx/about-us/news-and-events/news/wesco-international-announces-completion-of-merger-with-anixter-.html
- group: operate
  title: Contact Anixter
  type: Contact
  url: https://www.anixter.com/en_us/about-us/contact.html
- group: agent
  href: https://artifacts.apis.io/anixter-international/llms/anixter-international-llms.txt
  title: llms.txt
  type: LLMsTxt
  url: llms/anixter-international-llms.txt
- group: design
  href: https://artifacts.apis.io/anixter-international/conformance/anixter-international-conformance.yml
  title: Standards Conformance
  type: Conformance
  url: conformance/anixter-international-conformance.yml
- group: design
  href: https://artifacts.apis.io/anixter-international/conventions/anixter-international-conventions.yml
  title: API Conventions
  type: Conventions
  url: conventions/anixter-international-conventions.yml
- group: design
  href: https://artifacts.apis.io/anixter-international/lifecycle/anixter-international-lifecycle.yml
  title: Lifecycle
  type: Lifecycle
  url: lifecycle/anixter-international-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/anixter-international/plans/anixter-international-plans-pricing.yml
  title: Plans and Pricing
  type: Plans
  url: plans/anixter-international-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/anixter-international/rate-limits/anixter-international-rate-limits.yml
  title: Rate Limits
  type: RateLimits
  url: rate-limits/anixter-international-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/anixter-international/packages/anixter-international-packages.yml
  title: Packages
  type: Packages
  url: packages/anixter-international-packages.yml
coverage:
  checked: '2026-09-02'
  detail: Anixter runs a real MuleSoft Anypoint API platform — api.wesco.com resolves to api-wesco.lb.anypointdns.net and the Anypoint Exchange organization domain "anixter" has its public portal switched on — but that portal publishes zero public assets, so every API asset sits behind an Anypoint login, and the eCommerce integrations page that describes the EDI and punchout surface answers 403 behind a Cloudflare managed challenge on top of it.
  evidence:
  - status: 200
    url: https://anypoint.mulesoft.com/exchange/api/v2/portals/anixter
  - status: 200
    url: https://anypoint.mulesoft.com/exchange/api/v2/assets?domain=anixter&limit=50
  - status: 404
    url: https://anypoint.mulesoft.com/exchange/api/v2/portals/zzznotarealportal12345
  - status: 403
    url: https://www.anixter.com/en_us/services-and-solutions/supply-chain-services/ecommerce/integrations.html
  - status: 404
    url: https://api.wesco.com/.well-known/api-catalog
  reason: partner-login
  state: gated
created: '2026-03-23'
description: Anixter International was a leading global distributor of network and security solutions, electrical and electronic solutions, and utility power solutions. In June 2020, Anixter was acquired by Wesco International for approximately $4.5 billion, creating a combined company with over $17 billion in annual revenue. Anixter now operates as Wesco Anixter, providing B2B distribution, supply chain services, and digital integration capabilities including EDI, punchout catalogs, and procurement system integrations.
finops:
- has_sources: false
  method: generated
  name: Anixter International Finops
  primary_unit: request
  service_category: API
  slug: anixter-international-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/anixter-international.png
layout: provider
modified: '2026-09-02'
name: Anixter International
nav: Providers
network: true
overview: 'Anixter International is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include B2B Commerce, Cables, Data Communications, Distribution, and Electrical.


  Anixter International''s developer surface includes documentation, developer portal, and 16 more developer resources.'
plans:
- name: Anixter International Plans Pricing
  plan_count: 0
  slug: anixter-international-plans-pricing
press:
- date: ''
  title: WESCO International and Anixter ...
  url: https://www.prnewswire.com/news-releases/wesco-international-and-anixter-international-announce-merger-agreement-to-create-a-premier-electrical-and-data-communications-distribution-and-supply-chain-services-company-300985474.html
- date: ''
  title: What's New
  url: https://www.anixter.com/en_gb/about-us/news-and-events/news.html
- date: ''
  title: WESCO International Announces Completion of Merger ...
  url: https://www.sdmmag.com/articles/98194-wesco-international-announces-completion-of-merger-with-anixter
- date: ''
  title: XBRL Viewer
  url: https://www.sec.gov/ix?doc=/Archives/edgar/data/52795/000119312519324432/d860223d8k.htm
- date: ''
  title: Anixter International Inc. Announces the Acquisition of Tri-Ed
  url: https://securitytoday.com/articles/2014/08/11/anixter-international-inc-announces-the-acquisition-of-tri-ed.aspx?admgarea=ht.accesscontrol
random_paper: 8
rate_limits:
- limit_count: 0
  name: Anixter International Rate Limits
  slug: anixter-international-rate-limits
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 12.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.1
  coverage:
    artifact_dirs: 17
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 11.1
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/anixter-international/anixter-international-2026-06-20T172016.png
security:
- kind: domain-security
  name: Anixter International Domain Security
  slug: anixter-international-domain-security
  summary_line: TLSv1.3 · DMARC
slug: anixter-international
tags:
- B2B Commerce
- Cables
- Data Communications
- Distribution
- Electrical
- Industrial
- Network Infrastructure
- Security Solutions
- Supply Chain
- Wesco
- Fortune 500
website: https://www.anixter.com/en_us.html
---
