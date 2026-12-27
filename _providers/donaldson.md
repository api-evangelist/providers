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
- group: other
  href: https://artifacts.apis.io/donaldson/hosts/donaldson-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/donaldson-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.donaldson.com/en/terms-of-sale/
- group: operate
  title: ''
  type: Support
  url: https://support.donaldson.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.donaldson.com/en/privacy-notice/
- group: company
  title: ''
  type: Newsroom
  url: https://www.donaldson.com/en/resources/news/
- group: company
  title: ''
  type: Blog
  url: https://www.donaldson.com/en/resources/news/
- group: auth
  href: https://artifacts.apis.io/donaldson/security/donaldson-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/donaldson-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/donaldson
- group: company
  title: ''
  type: Website
  url: https://www.donaldson.com
coverage:
  checked: '2026-12-19'
  detail: Documentation page https://apiazportal.donaldson.com/apis returns HTML with no discoverable API spec.
  evidence:
  - status: 200
    url: https://apiazportal.donaldson.com/apis
  reason: no-machine-readable-spec
  state: unreadable
created: '2025-01-01'
description: Donaldson Company, Inc. is a global leader in designing, manufacturing, and servicing filtration solutions for engine, industrial air, oil, and liquid applications. Serving a broad range of industries—including aerospace, automotive, energy, and manufacturing—the company provides products such as air filters, oil filters, liquid filtration cartridges, and custom filtration systems. Its worldwide presence includes engineering, sales, and support facilities, and it emphasizes sustainability and innovation in its product portfolio. No public developer‑facing APIs have been identified at this time; this index will be updated if any become available.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/donaldson.png
layout: provider
modified: '2026-10-06'
name: Donaldson Company, Inc.
nav: Providers
network: true
overview: 'Donaldson Company, Inc. is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Filtration, Industrial, Manufacturing, Fortune 1000, and Engineering.


  Donaldson Company, Inc.''s developer surface includes support, engineering blog, and 7 more developer resources.'
press:
- date: ''
  title: Leveraging Data & AI for Customer-Centric Solutions with ...
  url: https://www.equisoft.com/podcasts/leveraging-enterprise-data-and-ai-for-customer-centric-solutions-with-jeff-donaldson-mutual-of-america-financial-group
- date: ''
  title: 'TeraAI: Production-Ready AI for SAP Solutions'
  url: https://www.linkedin.com/posts/allie-mills-digital-marketing_sean-donaldson-said-it-best-enterprises-activity-7459633667573747715-djp7
- date: ''
  title: Donaldson stock upgraded by Morgan Stanley on AI ...
  url: https://www.investing.com/news/analyst-ratings/donaldson-stock-upgraded-by-morgan-stanley-on-ai-exposure-and-aftermarket-strength-93CH-4375322
- date: ''
  title: Mighty Distributing Expands Heavy Duty Offering with ...
  url: https://www.prnewswire.com/news-releases/mighty-distributing-expands-heavy-duty-offering-with-donaldson-partnership-to-deliver-filtration-innovation-and-inventory-expertise-302499070.html
- date: ''
  title: Intellectual Property Policy Strategist Kirsten Donaldson ...
  url: https://www.hklaw.com/en/news/pressreleases/2026/04/intellectual-property-policy-strategist-kirsten-donaldson-joins
random_paper: 2
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.98
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 9.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/donaldson/donaldson-2026-06-20T180148.png
security:
- kind: domain-security
  name: Donaldson Company, Inc. Domain Security
  slug: donaldson-domain-security
  summary_line: TLSv1.3 · DMARC
slug: donaldson
tags:
- Filtration
- Industrial
- Manufacturing
- Fortune 1000
- Engineering
website: https://www.donaldson.com
---
