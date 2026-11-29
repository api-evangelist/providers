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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/revisamoselcoche-com/llms/revisamoselcoche-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/revisamoselcoche-com-llms.txt
- group: other
  href: https://artifacts.apis.io/revisamoselcoche-com/hosts/revisamoselcoche-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/revisamoselcoche-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://revisamoselcoche.com/legal-notice
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://revisamoselcoche.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://revisamoselcoche.com/login
- group: company
  title: ''
  type: Blog
  url: https://revisamoselcoche.com/blog
- group: auth
  href: https://artifacts.apis.io/revisamoselcoche-com/security/revisamoselcoche-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/revisamoselcoche-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://revisamoselcoche.com/
coverage:
  checked: '2026-11-23'
  detail: The provider's website offers no public API documentation or machine‑readable contracts.
  evidence:
  - status: 200
    url: https://revisamoselcoche.com/
  reason: no-developer-program
  state: none
created: '2026-11-23'
description: Revisamos el coche provides professional vehicle inspection services across Spain, offering detailed reports that include CARFAX history and a discount on car insurance. The platform connects customers with qualified inspectors in 52 provinces, ensuring transparency and safety when buying second‑hand cars. With over 2,500 customer reviews, the service aims to prevent fraud and unexpected issues by delivering thorough assessments before purchase.
image: https://revisamoselcoche.com/images/landing/home/banner-img.webp
layout: provider
modified: '2026-11-23'
name: Revisamos el coche
nav: Providers
network: true
overview: 'Revisamos el coche is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Automotive, Inspection, Spain, Used Cars, and Consumer Protection.


  Revisamos el coche''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 11.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.46
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.4
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Revisamos el coche Domain Security
  slug: revisamoselcoche-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: revisamoselcoche-com
tags:
- Automotive
- Inspection
- Spain
- Used Cars
- Consumer Protection
website: https://revisamoselcoche.com/
---
