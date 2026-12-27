---
access_model:
  confidence: low
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: true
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
- group: commercial
  href: https://artifacts.apis.io/stoic/plans/stoic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stoic-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/stoic/llms/stoic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stoic-llms.txt
- group: agent
  href: https://artifacts.apis.io/stoic/llms/stoic-site-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stoic-site-llms.txt
- group: other
  href: https://artifacts.apis.io/stoic/hosts/stoic-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/stoic-hosts.yml
- group: other
  href: https://artifacts.apis.io/stoic/vendors/stoic-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/stoic-vendors.yml
- group: auth
  href: https://artifacts.apis.io/stoic/security/stoic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stoic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getstoic.com/
- group: company
  title: ''
  type: Blog
  url: https://www.getstoic.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.getstoic.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.getstoic.com/getting-started/nMb4jABmc8oatYuUUyT5Q5
- group: commercial
  title: ''
  type: Pricing
  url: https://help.getstoic.com/getting-started/nMb4jABmc8oatYuUUyT5Q5/subscription--plans/6f9eBdDY7ngGS3y5u7kPU6
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getstoic.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getstoic.com/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.getstoic.com/privacy-policy
coverage:
  checked: '2026-12-23'
  detail: Stoic is a consumer journaling app whose site, 50-article help center (help.getstoic.com/llms.txt) and sitemap document no API, SDK or developer program; the only gated endpoint seen, feedback.getstoic.com/mcp, belongs to its Nolt-hosted feedback board (the page links stoic.nolt.io), not to a Stoic API.
  evidence:
  - status: 200
    url: https://help.getstoic.com/llms.txt
  - status: 200
    url: https://www.getstoic.com/sitemap.xml
  - status: 200
    url: https://feedback.getstoic.com/
  - status: 401
    url: https://feedback.getstoic.com/mcp
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Stoic provides a journaling application for iPhone, iPad, Mac, Apple Watch, Android, and the web. The app offers daily check‑ins, guided prompts, mood tracking, meditation and breathing exercises, and optional premium and AI‑enhanced features for users seeking structured reflection and mental wellbeing.
image: https://cdn.prod.website-files.com/66641a1aa7598439194a12b0/685ee629d3d6c55675e17db7_StoicJournalingApp.jpg
layout: provider
modified: '2026-12-23'
name: Stoic
nav: Providers
network: true
overview: 'Stoic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Journaling, Mental Health, Meditation, and Artificial Intelligence.


  Stoic''s developer surface includes engineering blog, support, getting-started guide, pricing, and 10 more developer resources.'
plans:
- name: Stoic Plans Pricing
  plan_count: 3
  slug: stoic-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Stoic Rate Limits
  slug: stoic-rate-limits
score:
  band: emerging
  composite: 19.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 12.1
      score: 10.1
      weight: 0.15
    base: 19.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.18
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Stoic Domain Security
  slug: stoic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stoic
tags:
- Company
- Journaling
- Mental Health
- Meditation
- Artificial Intelligence
- Wellbeing
website: https://getstoic.com/
---
