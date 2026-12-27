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
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/wendys/security/wendys-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wendys-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wendys-international
- group: company
  title: ''
  type: Website
  url: https://www.wendys.com
- group: other
  title: ''
  type: MobileApp
  url: https://www.wendys.com/wendys-app
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/wendys
- group: design
  href: https://artifacts.apis.io/wendys/json-ld/wendys-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/wendys-context.jsonld
- group: design
  href: https://artifacts.apis.io/wendys/vocabulary/wendys-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wendys-vocabulary.yml
description: The Wendy's Company is a leading international quick-service restaurant chain operating over 7,000 restaurants worldwide. Wendy's operates digital commerce channels including the Wendy's mobile app, online ordering, and a loyalty rewards program. The company uses AI-powered drive-thru ordering (FreshAI) powered by Google Cloud, and integrates with third-party delivery platforms including DoorDash, Grubhub, and Uber Eats. Wendy's uses PAR Technology for loyalty program advancement and NCR Aloha for POS systems. No public developer API is available; digital ordering is powered through internal platforms and third-party integrations.
examples:
- key_count: 2
  name: Wendys Restaurant Menu Item Example
  slug: wendys-restaurant-menu-item-example
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wendys.png
jsonld:
- class_count: 6
  name: Wendys Context
  property_count: 21
  slug: wendys-context
layout: provider
modified: '2026-05-03'
name: Wendys
nav: Providers
network: true
overview: 'Wendys is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Restaurant, Fast Food, Quick Service Restaurant, Online Ordering, and Loyalty.


  The Wendys catalog on APIs.io includes 1 JSON-LD context.'
press:
- date: ''
  title: Wendy's Taps Google Cloud to Revolutionize the Drive ...
  url: https://www.prnewswire.com/news-releases/wendys-taps-google-cloud-to-revolutionize-the-drive-thru-experience-with-artificial-intelligence-301819196.html
- date: ''
  title: Wendy's is planning to launch an AI chatbot to automate its ...
  url: https://www.facebook.com/KNWAnews/posts/wendys-is-planning-to-launch-an-ai-chatbot-to-automate-its-restaurants-drive-thr/634415388728090/
- date: ''
  title: Wendy's and Google Cloud Partner to Enhance the ...
  url: https://www.googlecloudpresscorner.com/2021-10-12-Wendys-and-Google-Cloud-Partner-to-Enhance-the-Wendys-Restaurant-Experience
- date: ''
  title: 'From the Farm to the Frosty®: Palantir and Wendy''s Partner ...'
  url: https://www.businesswire.com/news/home/20240807171687/en/From-the-Farm-to-the-Frosty-Palantir-and-Wendys-Partner-on-AI-and-Supply-Chain-Digitalization
- date: ''
  title: Leading Drive-Thru Innovation with Wendy's FreshAi
  url: https://www.wendys.com/blog/drive-thru-innovation-wendys-freshai
random_paper: 26
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 10.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.86
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 13.6
    contract_quality: 17.5
    developer_ergonomics: 0.0
    discoverability: 42.9
    operational_transparency: 4.8
  previous_composite: 9.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wendys/wendys-2026-06-20T201353.png
security:
- kind: domain-security
  name: Wendys Domain Security
  slug: wendys-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wendys
tags:
- Restaurant
- Fast Food
- Quick Service Restaurant
- Online Ordering
- Loyalty
website: https://www.wendys.com
---
