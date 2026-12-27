---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/cabot/plans/cabot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cabot-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cabot/rate-limits/cabot-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cabot-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cabot/finops/cabot-finops.yml
  title: ''
  type: FinOps
  url: finops/cabot-finops.yml
- group: auth
  href: https://artifacts.apis.io/cabot/security/cabot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cabot-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cabot-corporation
- group: company
  title: ''
  type: Website
  url: https://www.cabotcorp.com
- group: other
  title: ''
  type: Solutions
  url: https://www.cabotcorp.com/solutions
- group: company
  title: ''
  type: Investor Relations
  url: https://investor.cabot-corp.com/
- group: other
  title: ''
  type: Sustainability
  url: https://www.cabotcorp.com/responsibility
- group: company
  title: ''
  type: Newsroom
  url: https://www.cabotcorp.com/company/newsroom
- group: company
  title: ''
  type: Careers
  url: https://www.cabotcorp.com/company/careers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cabotcorp.com/information/privacy-policy
- group: other
  href: https://artifacts.apis.io/cabot/privacy/cabot-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cabot-privacy-policy.yml
created: '2026-03-23'
description: Cabot Corporation is a global specialty chemicals and performance materials company serving the transportation, infrastructure, environment, and consumer industries. The company's products include reinforcing carbons, specialty carbons, fumed silica, inkjet colorants, and engineered elastomer composites.
finops:
- has_sources: false
  method: generated
  name: Cabot Finops
  primary_unit: request
  service_category: API
  slug: cabot-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cabot.png
layout: provider
modified: '2026-07-25'
name: Cabot
nav: Providers
network: true
overview: Cabot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Specialty Chemicals, Performance Materials, Carbon Black, Manufacturing, and Company.
plans:
- name: Cabot Plans Pricing
  plan_count: 3
  slug: cabot-plans-pricing
press:
- date: ''
  title: Dr. CaBot presents a case [VIDEO]
  url: https://www.eurekalert.org/multimedia/1095666
- date: ''
  title: Cabot Corporation Selects Cognizant to Transform its ...
  url: https://www.prnewswire.com/news-releases/cabot-corporation-selects-cognizant-to-transform-its-digital-operating-model-301407994.html
- date: ''
  title: AI and ML in Healthcare
  url: https://www.cabotsolutions.com/ai-ml
- date: ''
  title: AI Investing – How to Navigate Past the Hype
  url: https://www.cabotwealth.com/daily/tech-stocks/ai-investing-how-to-navigate-past-the-hype
- date: ''
  title: The Dr. CaBot AI system was created to generate ...
  url: https://www.facebook.com/TheNewEnglandJournalofMedicine/posts/the-dr-cabot-ai-system-was-created-to-generate-differential-diagnoses-in-the-sty/1197451285748712/
random_paper: 1
rate_limits:
- limit_count: 5
  name: Cabot Rate Limits
  slug: cabot-rate-limits
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 9.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.2
  coverage:
    artifact_dirs: 10
    catalog_earned: 33.0
    catalog_earned_first_party: 0.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 7.1
  previous_composite: 8.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cabot/cabot-2026-06-20T173834.png
security:
- kind: domain-security
  name: Cabot Domain Security
  slug: cabot-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cabot
tags:
- Specialty Chemicals
- Performance Materials
- Carbon Black
- Manufacturing
- Company
- Fortune 1000
website: https://www.cabotcorp.com
---
