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
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 10.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Podimo provides a podcast and audiobook streaming service but no public machine‑readable API contract was found.
  name: Podimo API
  slug: podimo-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/podimo/llms/podimo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/podimo-llms.txt
- group: agent
  href: https://artifacts.apis.io/podimo/well-known/podimo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/podimo-well-known.yml
- group: other
  href: https://artifacts.apis.io/podimo/hosts/podimo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/podimo-hosts.yml
- group: other
  href: https://artifacts.apis.io/podimo/vendors/podimo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/podimo-vendors.yml
- group: auth
  href: https://artifacts.apis.io/podimo/security/podimo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/podimo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://podimo.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://podcasters.podimo.com/en
- group: start
  title: ''
  type: GettingStarted
  url: https://podimo.com/en/about
- group: company
  title: ''
  type: Blog
  url: https://podimo.com/en/blog
- group: company
  title: ''
  type: Careers
  url: https://careers.podimo.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://podimo.com/en/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://podimo.com/en/privacy-policy
coverage:
  checked: '2026-12-17'
  detail: API reference page returns a JavaScript‑rendered shell; no OpenAPI spec could be retrieved (GET https://api.podimo.com/openapi.json error).
  evidence:
  - status: error
    url: https://api.podimo.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-17'
description: Podimo is a podcast and audiobook streaming platform offering exclusive shows and a large library of audiobooks across multiple countries. It provides a home for listeners and creators, producing original audio content, collaborating with local talent, and supporting podcasters through a dedicated portal. The service is available on iOS, Android, and web, with features such as personalized recommendations, community guidelines, and various support resources.
image: https://podimo.com/images/international/hero.png
layout: provider
modified: '2026-12-17'
name: Podimo
nav: Providers
network: true
overview: 'Podimo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Podcasts, Audiobook, Streaming, and Media.


  Podimo''s developer surface includes getting-started guide, engineering blog, and 10 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 15.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.58
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 23.3
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Podimo Domain Security
  slug: podimo-domain-security
  summary_line: TLSv1.3 · DMARC
slug: podimo
tags:
- Company
- Podcasts
- Audiobook
- Streaming
- Media
website: https://podimo.com
---
