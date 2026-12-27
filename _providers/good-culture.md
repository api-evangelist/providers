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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: other
  href: https://artifacts.apis.io/good-culture/hosts/good-culture-hosts.yml
  title: ''
  type: Hosts
  url: hosts/good-culture-hosts.yml
- group: other
  href: https://artifacts.apis.io/good-culture/vendors/good-culture-vendors.yml
  title: ''
  type: Vendors
  url: vendors/good-culture-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://goodculture.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://goodculture.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/good-culture/security/good-culture-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/good-culture-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/good-culture/security/good-culture-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/good-culture-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://goodculture.com
coverage:
  checked: '2026-12-02'
  detail: Good Culture provides only a consumer website with no public API or developer documentation.
  evidence:
  - status: 200
    url: https://goodculture.com
  reason: no-developer-program
  state: none
created: '2026-12-02'
description: Good Culture is a consumer‑focused dairy brand founded in 2015, offering organic cottage cheese, cream cheese, sour cream and lactose‑free products. The company emphasizes simple ingredients, high protein content, and sustainable farming practices, partnering with 1% for the Planet. Their online store provides recipes, a community hub, and a retail locator, while the brand maintains an active presence on Instagram, TikTok and Facebook. Good Culture reports over $200 million in annual sales and has been featured in major media outlets such as Forbes, WSJ and Fast Company.
image: https://goodculture.com/wp-content/uploads/2025/01/default-featured-image.jpg
layout: provider
modified: '2026-12-02'
name: Good Culture
nav: Providers
network: true
overview: Good Culture is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Dairy, Food, Organic, and Consumer Brand.
random_paper: 2
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 15.1
      score: 19.6
      weight: 0.15
    base: 9.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.13
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 10.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/good-culture/good-culture-2026-12-08T212844.png
security:
- kind: domain-security
  name: Good Culture Domain Security
  slug: good-culture-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Good Culture Vulnerability Disclosure
  slug: good-culture-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: good-culture
tags:
- Company
- Dairy
- Food
- Organic
- Consumer Brand
website: https://goodculture.com
---
