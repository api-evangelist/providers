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
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/beluga/llms/beluga-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/beluga-llms.txt
- group: other
  href: https://artifacts.apis.io/beluga/hosts/beluga-hosts.yml
  title: ''
  type: Hosts
  url: hosts/beluga-hosts.yml
- group: other
  href: https://artifacts.apis.io/beluga/vendors/beluga-vendors.yml
  title: ''
  type: Vendors
  url: vendors/beluga-vendors.yml
- group: auth
  href: https://artifacts.apis.io/beluga/security/beluga-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beluga-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.trybeluga.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.trybeluga.ai/blog
- group: other
  title: ''
  type: Leadership
  url: https://www.trybeluga.ai/team
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trybeluga.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trybeluga.ai/terms
coverage:
  checked: '2026-12-10'
  detail: Homepage is a JavaScript‑rendered single‑page app with no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://www.trybeluga.ai/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-10'
description: Beluga is an influencer marketing agency that connects software companies with content creators to run targeted influencer campaigns. By leveraging creator expertise and audience insights, Beluga helps software firms increase brand awareness, generate qualified leads, and accelerate product adoption. The platform offers campaign management tools, performance analytics, and streamlined payment processing, enabling marketers to launch effective influencer initiatives in under two hours per month.
image: https://www.trybeluga.ai/opengraph-image
layout: provider
modified: '2026-12-10'
name: Beluga
nav: Providers
network: true
overview: 'Beluga is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Influencer Marketing, Software-as-a-Service, Advertising, and Creator Economy.


  Beluga''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 24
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
    artifact_dirs: 9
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
    discoverability: 57.1
    operational_transparency: 0.0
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
  name: Beluga Domain Security
  slug: beluga-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: beluga
tags:
- Company
- Influencer Marketing
- Software-as-a-Service
- Advertising
- Creator Economy
website: https://www.trybeluga.ai/
---
