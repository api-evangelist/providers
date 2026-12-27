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
  href: https://artifacts.apis.io/humanix/hosts/humanix-hosts.yml
  title: ''
  type: Hosts
  url: hosts/humanix-hosts.yml
- group: other
  href: https://artifacts.apis.io/humanix/vendors/humanix-vendors.yml
  title: ''
  type: Vendors
  url: vendors/humanix-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.humanix.ai/newsroom
- group: auth
  href: https://artifacts.apis.io/humanix/security/humanix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/humanix-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.humanix.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.humanix.ai/learn
- group: other
  title: ''
  type: Product
  url: https://www.humanix.ai/product
- group: company
  title: ''
  type: Blog
  url: https://www.humanix.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.humanix.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.humanix.ai/terms
- group: commercial
  href: https://artifacts.apis.io/humanix/terms/humanix-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/humanix-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/humanix/privacy/humanix-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/humanix-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/humanix/eligibility/humanix-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/humanix-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/humanix/data-license/humanix-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/humanix-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: The Humanix learning hub provides documentation but no machine‑readable OpenAPI or other contract was found.
  evidence:
  - status: 200
    url: https://www.humanix.ai/learn
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: Humanix provides AI‑driven user behavior analytics to detect and respond to social engineering attacks targeting employees. By analyzing cross‑channel interactions such as voice, video, chat, and email, Humanix identifies manipulation, deception, and persuasion attempts in real time. The platform helps security teams protect the human layer, reducing reliance on costly training programs and improving overall breach prevention. Founded by Keith Stewart, Humanix serves enterprises seeking advanced protection against AI‑powered social engineering threats.
image: https://cdn.prod.website-files.com/690bb7fe797294d03d966987/69cd5f4e2adf99b6f1ddcca1_open%20graph%20image%20-%20home%20-%20humanix.png
layout: provider
modified: '2026-10-29'
name: Humanix
nav: Providers
network: true
overview: 'Humanix is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Artificial Intelligence, User Behavior Analytics, and Social-Engineering.


  Humanix''s developer surface includes documentation, engineering blog, and 12 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 13.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.52
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 12.5
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/humanix/humanix-2026-11-03T133539.png
security:
- kind: domain-security
  name: Humanix Domain Security
  slug: humanix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: humanix
tags:
- Company
- Security
- Artificial Intelligence
- User Behavior Analytics
- Social-Engineering
website: https://www.humanix.ai/
---
