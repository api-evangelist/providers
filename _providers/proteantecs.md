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
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/proteantecs/security/proteantecs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/proteantecs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.proteantecs.com/
- group: company
  title: ''
  type: About
  url: https://www.proteantecs.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.proteantecs.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.proteantecs.com/blog/rss.xml
- group: operate
  title: ''
  type: Support
  url: https://www.proteantecs.com/contact
- group: operate
  title: ''
  type: Contact
  url: https://www.proteantecs.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://guc.proteantecs.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.proteantecs.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/proteantecs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/proteantecs
- group: company
  title: ''
  type: Twitter
  url: https://x.com/ProteanTecs
- group: company
  title: ''
  type: Careers
  url: https://www.proteantecs.com/careers
- group: company
  title: ''
  type: Partners
  url: https://www.proteantecs.com/partners
- group: company
  title: ''
  type: Press
  url: https://www.proteantecs.com/pressroom
- group: other
  title: ''
  type: KnowledgeBase
  url: https://www.proteantecs.com/knowledge-center
- group: agent
  href: https://artifacts.apis.io/proteantecs/llms/proteantecs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/proteantecs-llms.txt
- group: commercial
  href: https://artifacts.apis.io/proteantecs/plans/proteantecs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/proteantecs-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/proteantecs/rate-limits/proteantecs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/proteantecs-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/proteantecs/privacy/proteantecs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/proteantecs-privacy-policy.yml
coverage:
  checked: '2026-08-26'
  detail: proteanTecs markets "APIs and data connectors for seamless integration with ATEs and analytics tools" on its chip-production solution page, but the only host that serves that surface, support.proteantecs.com, answers anonymous callers with 401 {"status":401,"message":"User is missing, you are probably not logged in"} and returns a Cloudflare 403 interstitial on every deeper path, so the contract is reachable only inside a contracted customer tenant.
  evidence:
  - status: 401
    url: https://support.proteantecs.com/
  - status: 403
    url: https://support.proteantecs.com/openapi.json
  - status: 404
    url: https://www.proteantecs.com/openapi.json
  - status: 404
    url: https://www.proteantecs.com/.well-known/agent-card.json
  - status: 404
    url: https://www.proteantecs.com/llms.txt
  reason: customer-only-docs
  state: gated
created: '2026-08-26'
description: proteanTecs is an Israeli deep data analytics company for advanced electronics. It embeds on-chip monitoring Agents (UCT, margin, path margin, I/O and power monitors) into semiconductor designs and pairs them with cloud and edge machine-learning applications that report health, performance, reliability and quality of chips and systems from design through production test into field operation. Solutions cover power and performance optimization, RAS, functional safety and diagnostics, chip production, system production and advanced packaging, and are consumed by semiconductor, data center, AI/HPC, automotive, telecom and mobile customers. The company markets APIs and data connectors for integrating its analytics with ATE testers and third-party analytics tools, but publishes no public developer program, API reference or machine-readable contract.
image: https://www.proteantecs.com/hubfs/Website/Global/Logos/proteantecs-logo-light.svg
layout: provider
modified: '2026-08-26'
name: proteanTecs
nav: Providers
network: true
overview: 'proteanTecs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, Chip Monitoring, Deep Data Analytics, and Electronics.


  proteanTecs'' developer surface includes engineering blog, support, and 18 more developer resources.'
plans:
- name: proteanTecs Plans Pricing
  plan_count: 0
  slug: proteantecs-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: proteanTecs Rate Limits
  slug: proteantecs-rate-limits
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 11.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.23
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 11.2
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
screenshot: https://apis.io/screenshots/proteantecs/proteantecs-2026-10-11T113057.png
security:
- kind: domain-security
  name: proteanTecs Domain Security
  slug: proteantecs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: proteantecs
tags:
- Company
- Semiconductors
- Chip Monitoring
- Deep Data Analytics
- Electronics
- Machine Learning
- Reliability
- Silicon Lifecycle Management
- Test and Measurement
- Advanced Packaging
website: https://www.proteantecs.com/
---
