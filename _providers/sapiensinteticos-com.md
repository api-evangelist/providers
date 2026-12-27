---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
  href: https://artifacts.apis.io/sapiensinteticos-com/llms/sapiensinteticos-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sapiensinteticos-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/sapiensinteticos-com/well-known/sapiensinteticos-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sapiensinteticos-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/sapiensinteticos-com/hosts/sapiensinteticos-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sapiensinteticos-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sapiensinteticos-com/vendors/sapiensinteticos-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sapiensinteticos-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sapiensinteticos.com/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sapiensinteticos.com/en/privacy
- group: company
  title: ''
  type: Blog
  url: https://blog.sapiensinteticos.com/
- group: auth
  href: https://artifacts.apis.io/sapiensinteticos-com/security/sapiensinteticos-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sapiensinteticos-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sapiensinteticos.com/
coverage:
  checked: '2026-11-23'
  detail: The provider lists an API reference URL (https://www.sapiensinteticos.com/api) which returns 404, and no developer documentation or public endpoints are found.
  evidence:
  - status: 404
    url: https://www.sapiensinteticos.com/api
  reason: no-developer-program
  state: none
created: '2026-11-23'
description: Synthetic Sapiens is an AI studio that builds studios, offering invite‑only synthetic AI tools, courses, and community resources. It provides generative AI engines, mentorship, and a platform for creators to develop and share AI‑driven projects, emphasizing depth over volume and personalized experiences.
image: https://sapiensinteticos.b-cdn.net/static/assets/og-default.png
layout: provider
modified: '2026-11-23'
name: Synthetic Sapiens
nav: Providers
network: true
overview: 'Synthetic Sapiens is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Studio, Generative, Community, and Invite Only.


  Synthetic Sapiens'' developer surface includes engineering blog and 8 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 9.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.25
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Synthetic Sapiens Domain Security
  slug: sapiensinteticos-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sapiensinteticos-com
tags:
- Artificial Intelligence
- Studio
- Generative
- Community
- Invite Only
website: https://sapiensinteticos.com/
---
