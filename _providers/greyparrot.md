---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.greyparrot.ai/resources/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/greyparrot/security/greyparrot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/greyparrot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.greyparrot.ai
- group: company
  title: ''
  type: About
  url: https://www.greyparrot.ai/about-us
- group: company
  title: ''
  type: Blog
  url: https://www.greyparrot.ai/resources/blog
- group: operate
  title: ''
  type: Support
  url: https://www.greyparrot.ai/customer-support
- group: operate
  title: ''
  type: Contact
  url: https://www.greyparrot.ai/contact
- group: start
  title: ''
  type: Login
  url: https://analyzer.greyparrot.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.greyparrot.ai/en/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.greyparrot.ai/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/greyparrot
- group: agent
  href: https://artifacts.apis.io/greyparrot/llms/greyparrot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/greyparrot-llms.txt
- group: commercial
  href: https://artifacts.apis.io/greyparrot/terms/greyparrot-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/greyparrot-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/greyparrot/privacy/greyparrot-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/greyparrot-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/greyparrot/data-license/greyparrot-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/greyparrot-data-license.yml
created: '2026-07-17'
description: Greyparrot is a London-based AI waste analytics company that turns materials recovery facilities (MRFs) into data-driven operations. Its Greyparrot Analyzer uses computer-vision cameras mounted over waste conveyor belts to identify, count, and measure the composition of waste streams in real time, giving recyclers continuous visibility into what flows through their plant. The Greyparrot Sync product routes that analytics stream into existing operational control systems, ERP platforms, Power BI dashboards, and OEM sortation hardware (robotic arms, air-jet systems, balers, belt control), while Deepnest turns real-world recovery data into design feedback for packaging brands. Backed by Speedinvest, Greyparrot serves recyclers, equipment manufacturers, and consumer-goods companies working to raise recycling rates and automate compliance reporting. The company does not currently publish a public developer API, SDKs, or OpenAPI definition; this profile captures its public web, product,
  and content surface.
image: https://www.greyparrot.ai/hubfs/gpr01/Featured%20images/Featured%20image%20packaging.jpg
layout: provider
modified: '2026-10-06'
name: Greyparrot
nav: Providers
network: true
overview: 'Greyparrot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Computer Vision, Waste Management, and Recycling.


  Greyparrot''s developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 14.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.84
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 13.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/greyparrot/greyparrot-2026-07-25T220324.png
security:
- kind: domain-security
  name: Greyparrot Domain Security
  slug: greyparrot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: greyparrot
tags:
- Company
- Artificial Intelligence
- Computer Vision
- Waste Management
- Recycling
- Sustainability
- Circular Economy
- Analytics
- Materials Recovery
- Environmental
website: https://www.greyparrot.ai
---
