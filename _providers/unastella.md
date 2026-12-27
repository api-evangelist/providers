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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/unastella/hosts/unastella-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/unastella-hosts.yml
- group: auth
  href: https://artifacts.apis.io/unastella/security/unastella-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unastella-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.unastella.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.unastella.com/en/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.unastella.com/en/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.unastella.com/en/contact/inquiry
- group: company
  title: ''
  type: Careers
  url: https://unastella.ninehire.site/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/unastella/
coverage:
  checked: '2026-12-24'
  detail: UNASTELLA is a Korean launch-vehicle maker whose site www.unastella.com links no developer portal, docs host, API reference or GitHub org, and no contract answered at www.unastella.com/openapi.json, /swagger.json, /graphql or /.well-known/agent-card.json (all 404).
  evidence:
  - status: 200
    url: https://www.unastella.com/
  - status: 200
    url: https://www.unastella.com/sitemap_en-US.xml
  - status: 404
    url: https://www.unastella.com/openapi.json
  - status: 404
    url: https://www.unastella.com/swagger.json
  - status: 404
    url: https://www.unastella.com/graphql
  - status: 404
    url: https://www.unastella.com/.well-known/agent-card.json
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Unastella (styled UNASTELLA, Korean 우나스텔라; UNASTELLA Corporation) is a South Korean private launch-vehicle startup pitched as "the fastest way from earth to space". It designs and builds its own propulsion, including an electric motor pump-fed liquid rocket engine burning LOX and jet fuel. Its rocket line is UNA EXPRESS and UNA STELLA, and it sells launch services, space engineering and ground solutions from sites in Yeoju, Daejeon and Goheung. The company publishes no public developer API, documentation or developer portal.
image: https://framerusercontent.com/images/mrdtsWT5moFhDL88myGCPHDa1c.png
layout: provider
modified: '2026-12-24'
name: Unastella
nav: Providers
network: true
overview: 'Unastella is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Aerospace, Space, Rockets, and Launch Services.


  Unastella''s developer surface includes support and 7 more developer resources.'
plans:
- name: Unastella Plans Pricing
  plan_count: 0
  slug: unastella-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Unastella Rate Limits
  slug: unastella-rate-limits
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.34
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Unastella Domain Security
  slug: unastella-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: unastella
tags:
- Company
- Aerospace
- Space
- Rockets
- Launch Services
- South Korea
website: https://www.unastella.com/
---
