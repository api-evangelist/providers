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
  type: Website
  url: https://vervemotion.com/
- group: company
  title: ''
  type: About
  url: https://vervemotion.com/about/
- group: other
  title: ''
  type: Solutions
  url: https://vervemotion.com/solutions/
- group: other
  title: ''
  type: CaseStudies
  url: https://vervemotion.com/customer-results/
- group: operate
  title: ''
  type: FAQ
  url: https://vervemotion.com/faq/
- group: operate
  title: ''
  type: ContactUs
  url: https://vervemotion.com/contact-us/
- group: start
  title: ''
  type: Login
  url: https://logic.vervemotion.com/
- group: company
  title: ''
  type: Partners
  url: https://learn.vervemotion.com/partner-program
- group: company
  title: ''
  type: Blog
  url: https://blog.vervemotion.com/
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.vervemotion.com/rss.xml
- group: company
  title: ''
  type: Careers
  url: https://vervemotion.com/careers/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vervemotion.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vervemotion.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/verve-motion/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@VerveMotion
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/vervemotion/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/verve-motion_stock/
- group: auth
  href: https://artifacts.apis.io/verve-motion/security/verve-motion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/verve-motion-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/verve-motion/llms/verve-motion-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/verve-motion-llms.txt
- group: commercial
  href: https://artifacts.apis.io/verve-motion/terms/verve-motion-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/verve-motion-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/verve-motion/privacy/verve-motion-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/verve-motion-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/verve-motion/eligibility/verve-motion-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/verve-motion-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/verve-motion/ai-preferences/verve-motion-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/verve-motion-ai-preferences.yml
coverage:
  checked: '2026-08-05'
  detail: 'Verve Motion ships an exosuit plus the Verve Logic analytics portal, but no developer surface of any kind — /developers, /docs, /api and /llms.txt on vervemotion.com all return a hard 404, and the Verve Logic app at logic.vervemotion.com is a customer-only React SPA whose robots.txt is "disallow: /".'
  evidence:
  - status: 404
    url: https://vervemotion.com/developers
  - status: 404
    url: https://vervemotion.com/api
  - status: 404
    url: https://vervemotion.com/llms.txt
  - status: 200
    url: https://logic.vervemotion.com/robots.txt
  reason: no-developer-program
  state: none
created: '2026-08-05'
description: Verve Motion is a wearable robotics company spun out of the Harvard Biodesign Lab that builds SafeLift, a soft powered exosuit for industrial workers who lift repetitively. Inertial sensors woven into the suit detect lifting motion and trigger assistive force that the company says takes up to 40% of the strain off a worker's back, while Verve Logic — its cloud platform — collects the resulting movement data and reports ergonomic risk, unsafe-posture trends and exosuit utilization to safety managers. SafeLift is sold as a subscription bundling the exosuit, the Verve Logic data portal and Verve Care support, and is distributed in part through partners such as HexArmor. Verve Motion publishes no public developer program, API reference or machine-readable specification; the Verve Logic portal at logic.vervemotion.com is a customer-only single-page application that disallows crawling in robots.txt.
image: https://vervemotion.com/wp-content/uploads/2022/06/Verve_Favicon.png
layout: provider
modified: '2026-08-05'
name: Verve Motion
nav: Providers
network: true
overview: 'Verve Motion is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Wearables, Worker Safety, and Ergonomics.


  Verve Motion''s developer surface includes FAQ, engineering blog, YouTube channel, and 20 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.26
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 13.3
  provenance: null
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
screenshot: https://apis.io/screenshots/verve-motion/verve-motion-2026-09-02T165809.png
security:
- kind: domain-security
  name: Verve Motion Domain Security
  slug: verve-motion-domain-security
  summary_line: TLSv1.3 · DMARC
slug: verve-motion
tags:
- Company
- Robotics
- Wearables
- Worker Safety
- Ergonomics
- Industrial
- Warehousing
- Logistics
- Hardware
- Analytics
website: https://vervemotion.com/
---
