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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/askmyclass-now-soundkins/plans/askmyclass-now-soundkins-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/askmyclass-now-soundkins-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/askmyclass-now-soundkins/llms/askmyclass-now-soundkins-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/askmyclass-now-soundkins-llms.txt
- group: other
  href: https://artifacts.apis.io/askmyclass-now-soundkins/hosts/askmyclass-now-soundkins-hosts.yml
  title: ''
  type: Hosts
  url: hosts/askmyclass-now-soundkins-hosts.yml
- group: other
  href: https://artifacts.apis.io/askmyclass-now-soundkins/vendors/askmyclass-now-soundkins-vendors.yml
  title: ''
  type: Vendors
  url: vendors/askmyclass-now-soundkins-vendors.yml
- group: auth
  href: https://artifacts.apis.io/askmyclass-now-soundkins/security/askmyclass-now-soundkins-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/askmyclass-now-soundkins-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.soundkins.com/
- group: company
  title: ''
  type: Blog
  url: https://www.soundkins.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.soundkins.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.soundkins.com/help-center
- group: start
  title: ''
  type: Login
  url: https://play.soundkins.com/auth
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.soundkins.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.soundkins.com/privacy-policy
created: '2026-12-09'
description: Soundkins (listed in the Y Combinator portfolio as "AskMyClass, now Soundkins") is a Pre-K to Kindergarten supplemental literacy program made by Hoogalit Inc. It adds five-minute, zero-prep interactive videos for phonemic awareness, letter sounds and blending on top of a school's core curriculum (such as CKLA), for Tier 1 whole-group use and Tier 2/3 intervention, with digital activities and printables. Teachers and schools use it through the web app at play.soundkins.com. No public developer API, documentation or developer portal is published on soundkins.com.
image: https://pub-bb2e103a32db4e198524a2e9ed8f35b4.r2.dev/lovp_2x8jsmznqj9gvsywmc93h6y8rs/1efb53b966fc41521f8bf3c3360b860c_1796237094561.png
layout: provider
modified: '2026-12-09'
name: Soundkins
nav: Providers
network: true
overview: 'Soundkins is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, Early Literacy, and Phonics.


  Soundkins'' developer surface includes engineering blog, pricing, support, and 9 more developer resources.'
plans:
- name: Soundkins Plans Pricing
  plan_count: 3
  slug: askmyclass-now-soundkins-plans-pricing
random_paper: 23
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 18.4
      score: 10.2
      weight: 0.15
    base: 19.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.05
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Soundkins Domain Security
  slug: askmyclass-now-soundkins-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: askmyclass-now-soundkins
tags:
- Company
- Education
- EdTech
- Early Literacy
- Phonics
- K-12
- Y Combinator
website: https://www.soundkins.com/
---
