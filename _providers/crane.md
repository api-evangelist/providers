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
  source: []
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
artifact_total: 0
common:
- group: company
  title: ''
  type: CraneCoWebsite
  url: https://www.craneco.com/
- group: company
  title: ''
  type: CraneNXTWebsite
  url: https://www.cranenxt.com/
- group: company
  title: ''
  type: CraneCoInvestorRelations
  url: https://investors.craneco.com/
- group: company
  title: ''
  type: CraneNXTInvestorRelations
  url: https://investors.cranenxt.com/
- group: other
  title: ''
  type: CraneCoBusinesses
  url: https://www.craneco.com/businesses
- group: other
  title: ''
  type: CraneNXTBusinesses
  url: https://www.cranenxt.com/businesses
- group: other
  title: ''
  type: SeparationAnnouncement
  url: https://investors.cranenxt.com/news-releases/news-release-details/crane-holdings-co-completes-separation-crane-nxt
- group: company
  title: ''
  type: CareersCraneCo
  url: https://careers.craneco.com/
- group: company
  title: ''
  type: CareersCraneNXT
  url: https://careers.cranenxt.com/
- group: operate
  title: ''
  type: ContactCraneCo
  url: https://www.craneco.com/contact-us
- group: operate
  title: ''
  type: ContactCraneNXT
  url: https://www.cranenxt.com/contact-us
- group: company
  title: ''
  type: CraneCoLinkedIn
  url: https://www.linkedin.com/company/crane-co/
- group: company
  title: ''
  type: CraneNXTLinkedIn
  url: https://www.linkedin.com/company/crane-nxt/
- group: agent
  title: ''
  type: LlmsText
  url: https://craneco.com/llms.txt
created: '2024-01-01'
description: 'Crane Co. (NYSE: CR) and its sister company Crane NXT (NYSE: CXT) are industrial manufacturing companies that resulted from the 2023 split of the legacy Crane Holdings, Co. Crane Co. is a diversified manufacturer of highly engineered industrial products serving aerospace and electronics, process flow technologies, and engineered materials markets. Crane NXT is a global leader in trusted technology solutions for payment, security, and authentication including currency, banknote, and authentication products. No public APIs or developer portals are published; integrations with industrial customers are arranged through enterprise channels.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/crane.png
layout: provider
modified: '2026-04-28'
name: Crane
nav: Providers
network: true
overview: Crane is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Aerospace, Authentication, Currency, Diversified Manufacturer, and Electronics.
press:
- date: ''
  title: NSWC Crane recently led the third annual Robust AI Test ...
  url: https://www.facebook.com/NSWCCrane/posts/nswc-crane-recently-led-the-third-annual-robust-ai-test-event-raite-in-playas-ne/1366147725556445/
- date: ''
  title: Can we build better AI? Consider the case of the loom vs. the ...
  url: https://also.roybahat.com/can-we-build-better-ai-consider-the-case-of-the-crane-vs-the-loom-e65f652d4454
- date: ''
  title: Artificial intelligence and the leadership lens
  url: https://www.cranebriefing.com/news/artificial-intelligence-and-the-leadership-lens/8121052.article
- date: ''
  title: 'Hearing Wrap Up: The U.S. Must Develop and Advance ...'
  url: https://oversight.house.gov/release/hearing-wrap-up-the-u-s-must-develop-and-advance-artificial-intelligence-to-dominate-the-tech-race/
- date: ''
  title: CPI News and Updates
  url: https://www.cranepi.com/en/news
random_paper: 1
score:
  band: minimal
  composite: 2.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.93
      facet: regulatory
      mean: 19.5
      score: 0.0
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.62
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
  previous_composite: 2.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/crane/crane-2026-06-20T175210.png
slug: crane
tags:
- Aerospace
- Authentication
- Currency
- Diversified Manufacturer
- Electronics
- Engineered Materials
- Industrial
- Payments
- Process Flow Technologies
- Security
- Fortune 1000
---
