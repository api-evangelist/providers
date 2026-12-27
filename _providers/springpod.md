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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/springpod/llms/springpod-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/springpod-llms.txt
- group: agent
  href: https://artifacts.apis.io/springpod/well-known/springpod-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/springpod-well-known.yml
- group: other
  href: https://artifacts.apis.io/springpod/hosts/springpod-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/springpod-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.springpod.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.partners.springpod.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://partners.springpod.com/resources/blog
- group: auth
  href: https://artifacts.apis.io/springpod/security/springpod-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/springpod-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.springpod.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.springpod.com
  reason: no-developer-program
  state: none
created: '2026-12-22'
description: Springpod is an online platform that provides free virtual work experience programmes for students and apprentices. Users can complete immersive virtual placements with partner employers and universities, earn certificates, and showcase their skills to improve university applications and job prospects. The service supports a wide range of sectors, offering virtual-to-reality experiences, career guidance, and resources for teachers and education providers. Springpod aims to democratise work experience, helping learners gain real‑world insights without the need for physical placements.
image: https://www.springpod.com/main-og-image.png
layout: provider
modified: '2026-12-22'
name: Springpod
nav: Providers
network: true
overview: 'Springpod is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Virtual Work, Free, Certificates, and Platform.


  Springpod''s developer surface includes pricing, engineering blog, and 6 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 18.4
      score: 4.4
      weight: 0.15
    base: 10.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.53
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 14.3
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
    regime: Education & Research
    regime_id: education
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Springpod Domain Security
  slug: springpod-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: springpod
tags:
- Education
- Virtual Work
- Free
- Certificates
- Platform
website: https://www.springpod.com
---
