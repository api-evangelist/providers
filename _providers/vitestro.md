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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/vitestro/well-known/vitestro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vitestro-well-known.yml
- group: other
  href: https://artifacts.apis.io/vitestro/hosts/vitestro-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vitestro-hosts.yml
- group: auth
  href: https://artifacts.apis.io/vitestro/security/vitestro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vitestro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vitestro.com/
- group: company
  title: ''
  type: Blog
  url: https://vitestro.com/news/
- group: operate
  title: ''
  type: Support
  url: https://vitestro.com/contact/
- group: operate
  title: ''
  type: FAQ
  url: https://vitestro.com/faq/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vitestro.com/privacy-policy/
- group: company
  title: ''
  type: Careers
  url: https://vitestro.com/about-us/careers/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vitestro/
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/vitestro
coverage:
  checked: '2026-12-24'
  detail: Vitestro sells the Aletta autonomous robotic phlebotomy device; vitestro.com and its page sitemap (15 pages covering Aletta, customer success, about, FAQ, careers) name no developer portal, API reference, OpenAPI/AsyncAPI/GraphQL contract or integration docs, and the pre-flight contract probes on vitestro.com and api.vitestro.com found nothing.
  evidence:
  - status: 200
    url: https://vitestro.com/
  - status: 200
    url: https://vitestro.com/page-sitemap.xml
  - status: 404
    url: https://github.com/vitestro
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Vitestro is a Netherlands-based (Utrecht) medical robotics company combining engineering with clinical expertise to transform diagnostic blood collection. Its product, Aletta, is marketed as the world's first Autonomous Robotic Phlebotomy Device (ARPD), developed with hospitals and laboratories, CE marked and granted FDA De Novo authorization. Its public website publishes no developer portal, API documentation or public API.
image: https://vitestro.b-cdn.net/app/uploads/2026/01/cropped-vitestro-192x192.png
layout: provider
modified: '2026-12-24'
name: Vitestro
nav: Providers
network: true
overview: 'Vitestro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Medical Robotics, Healthcare, and Phlebotomy.


  Vitestro''s developer surface includes engineering blog, support, FAQ, and 8 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 12.1
      score: 10.1
      weight: 0.15
    base: 7.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.62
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
    developer_ergonomics: 7.0
    discoverability: 48.2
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
    score: 10.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vitestro Domain Security
  slug: vitestro-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: vitestro
tags:
- Company
- Medical Devices
- Medical Robotics
- Healthcare
- Phlebotomy
- Laboratory Diagnostics
website: https://vitestro.com/
---
