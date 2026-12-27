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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documented on the OneDay demo page, but no machine‑readable contract was found.
  name: OneDay API
  slug: oneday-api
artifact_total: 2
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.oneday.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oneday.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.oneday.com/blog
- group: other
  href: https://artifacts.apis.io/oneday/hosts/oneday-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oneday-hosts.yml
- group: auth
  href: https://artifacts.apis.io/oneday/security/oneday-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oneday-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.oneday.com
coverage:
  checked: '2026-12-17'
  detail: Demo page renders via JavaScript and provides no machine‑readable OpenAPI spec despite probing common spec URLs, resulting in no contract.
  evidence:
  - status: 403
    url: https://api.oneday.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-17'
description: OneDay provides personalized video automation solutions that enable businesses to create, customize, and send video messages at scale. Their platform automates follow‑up communications, turning each outreach into an engaging, data‑driven video experience. By integrating scripting, AI‑driven personalization, and analytics, OneDay helps sales, marketing, and support teams build stronger relationships, increase engagement, and accelerate deal cycles across industries such as real‑estate, senior living, and multifamily housing. The service includes a library of templates, a visual editor, and API access for seamless workflow integration.
image: https://framerusercontent.com/assets/RapwqNjpZZTaK2KGZCxbQAMYA8.png
layout: provider
modified: '2026-12-17'
name: OneDay
nav: Providers
network: true
overview: 'OneDay is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Video, Automation, Personalization, and Sales.


  OneDay''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 9.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.91
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OneDay Domain Security
  slug: oneday-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: oneday
tags:
- Company
- Video
- Automation
- Personalization
- Sales
website: https://www.oneday.com
---
