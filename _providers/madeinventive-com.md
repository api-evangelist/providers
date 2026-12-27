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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/madeinventive-com/llms/madeinventive-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/madeinventive-com-llms.txt
- group: other
  href: https://artifacts.apis.io/madeinventive-com/hosts/madeinventive-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/madeinventive-com-hosts.yml
- group: company
  title: ''
  type: Blog
  url: https://www.madeinventive.com/blog
- group: auth
  href: https://artifacts.apis.io/madeinventive-com/security/madeinventive-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/madeinventive-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.madeinventive.com/
coverage:
  checked: '2026-10-24'
  detail: The provider’s website is a JavaScript‑rendered site with no machine‑readable API specification discovered.
  evidence:
  - status: 200
    url: https://www.madeinventive.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-24'
description: Inventive builds the quality standard for customer‑facing AI, offering built‑in quality and learning systems that enable businesses to deploy reliable, performant AI experiences. Founded by the team behind embedded analytics at Looker/Google, the company is backed by Wing VC and focuses on AI‑driven analytics, compliance, and continuous improvement for enterprise applications.
image: https://framerusercontent.com/assets/ZHit9rOKlMLvgQ7cJ7tzGGS9Yrs.png
layout: provider
modified: '2026-10-24'
name: Inventive
nav: Providers
network: true
overview: 'Inventive is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Analytics, Enterprise, Quality, and Customer-Facing.


  Inventive''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 15.1
      score: 3.9
      weight: 0.15
    base: 6.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.32
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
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
  previous_composite: 4.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/madeinventive-com/madeinventive-com-2026-11-03T135209.png
security:
- kind: domain-security
  name: Inventive Domain Security
  slug: madeinventive-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: madeinventive-com
tags:
- Artificial Intelligence
- Analytics
- Enterprise
- Quality
- Customer-Facing
- Company
website: https://www.madeinventive.com/
---
