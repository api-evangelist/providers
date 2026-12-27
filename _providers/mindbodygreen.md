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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/mindbodygreen/llms/mindbodygreen-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mindbodygreen-llms.txt
- group: agent
  href: https://artifacts.apis.io/mindbodygreen/well-known/mindbodygreen-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mindbodygreen-well-known.yml
- group: other
  href: https://artifacts.apis.io/mindbodygreen/hosts/mindbodygreen-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mindbodygreen-hosts.yml
- group: other
  href: https://artifacts.apis.io/mindbodygreen/vendors/mindbodygreen-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mindbodygreen-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://help.mindbodygreen.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mindbodygreen
- group: auth
  href: https://artifacts.apis.io/mindbodygreen/security/mindbodygreen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mindbodygreen-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mindbodygreen.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mindbodygreen.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mindbodygreen.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.mindbodygreen.com/articles
coverage:
  checked: '2026-12-16'
  detail: No API host resolved; api.mindbodygreen.com DNS failed (HTTP status N/A)
  evidence:
  - status: DNS_ERROR
    url: https://api.mindbodygreen.com
  reason: not-a-software-company
  state: none
created: '2026-12-16'
description: Mindbodygreen is a digital media and wellness company offering content, products, and services focused on health, nutrition, fitness, mindfulness, and personal development. Through its website and mobile platforms, it provides articles, videos, podcasts, online courses, and an e‑commerce shop selling supplements, fitness gear, and wellness products. The brand emphasizes evidence‑based advice and community engagement to help users improve their overall well‑being.
layout: provider
modified: '2026-12-16'
name: Mindbodygreen
nav: Providers
network: true
overview: 'Mindbodygreen is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Wellness, Media, Health, Nutrition, and Fitness.


  Mindbodygreen''s developer surface includes documentation, engineering blog, and 9 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.42
      facet: regulatory
      mean: 12.1
      score: 9.3
      weight: 0.15
    base: 11.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.1
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 51.8
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mindbodygreen Domain Security
  slug: mindbodygreen-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mindbodygreen
tags:
- Wellness
- Media
- Health
- Nutrition
- Fitness
website: https://www.mindbodygreen.com
---
