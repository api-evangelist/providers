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
api_count: 1
apis:
- description: Kadenza provides a SaaS platform for AI‑assisted personal branding, with endpoints documented on the developer portal.
  name: Kadenza API
  slug: api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/kadenza-ai/llms/kadenza-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kadenza-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/kadenza-ai/well-known/kadenza-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kadenza-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/kadenza-ai/hosts/kadenza-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kadenza-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/kadenza-ai/vendors/kadenza-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kadenza-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.kadenza.ai/login
- group: auth
  href: https://artifacts.apis.io/kadenza-ai/security/kadenza-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kadenza-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kadenza.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://kadenza.ai/docs
- group: company
  title: ''
  type: Blog
  url: https://kadenza.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kadenza.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kadenza.ai/terms
coverage:
  checked: '2026-11-13'
  detail: Docs page returns a JavaScript‑rendered shell without a machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://kadenza.ai/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-13'
description: Kadenza is a SaaS platform that helps experts, coaches, and founders build and scale personal brands using AI‑assisted content creation, scheduling, and audience engagement tools. It offers a dashboard for research, drafting, calendar management, and lead tracking, integrating with Claude or ChatGPT for AI‑generated talking points. The service includes a Done‑For‑You plan where the Kadenza team produces content for clients, and a self‑service option for users to run the workflow themselves. Kadenza emphasizes data ownership, privacy, and flexible pricing for early adopters.
image: https://kadenza.ai/opengraph-image.png?opengraph-image.2y9v6m3yhem3u.png
layout: provider
modified: '2026-11-13'
name: Kadenza
nav: Providers
network: true
overview: 'Kadenza is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Software-as-a-Service, Personal Branding, Artificial Intelligence, Content Creation, and Marketing.


  Kadenza''s developer surface includes documentation, engineering blog, and 9 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 14.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.99
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kadenza-ai/kadenza-ai-2026-12-08T222312.png
security:
- kind: domain-security
  name: Kadenza Domain Security
  slug: kadenza-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kadenza-ai
tags:
- Software-as-a-Service
- Personal Branding
- Artificial Intelligence
- Content Creation
- Marketing
website: https://kadenza.ai/
---
