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
  href: https://artifacts.apis.io/vella-bioscience/llms/vella-bioscience-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vella-bioscience-llms.txt
- group: agent
  href: https://artifacts.apis.io/vella-bioscience/well-known/vella-bioscience-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vella-bioscience-well-known.yml
- group: other
  href: https://artifacts.apis.io/vella-bioscience/hosts/vella-bioscience-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vella-bioscience-hosts.yml
- group: other
  href: https://artifacts.apis.io/vella-bioscience/vendors/vella-bioscience-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vella-bioscience-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://vellabio.com/blogs/news
- group: start
  title: ''
  type: Login
  url: https://vellabio.com/tools/recurring/login/
- group: auth
  href: https://artifacts.apis.io/vella-bioscience/security/vella-bioscience-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vella-bioscience-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vellabio.com
- group: docs
  title: ''
  type: Documentation
  url: https://vellabio.com/pages/science-behind-female-arousal
- group: company
  title: ''
  type: Blog
  url: https://vellabio.com/blogs/vella-voice
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vellabio.com/pages/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vellabio.com/pages/terms-of-service
created: '2026-12-24'
description: Vella Bioscience develops women’s intimate care and sexual wellness products using biotech innovations such as nano‑encapsulated liposomal cannabidiol. Founded in 2020, the company offers vaginal inserts, lubricants and arousal lotions aimed at relieving pelvic pain, dryness and enhancing orgasm, while publishing research on female sexual health.
image: http://vellabio.com/cdn/shop/files/Thumb_Vella.png?v=1776095750
layout: provider
modified: '2026-12-24'
name: Vella Bioscience
nav: Providers
network: true
overview: 'Vella Bioscience is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Wellness, Biotechnology, and Sexual Health.


  Vella Bioscience''s developer surface includes documentation, engineering blog, and 10 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 13.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.06
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vella Bioscience Domain Security
  slug: vella-bioscience-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: vella-bioscience
tags:
- Company
- Health
- Wellness
- Biotechnology
- Sexual Health
website: https://vellabio.com
---
