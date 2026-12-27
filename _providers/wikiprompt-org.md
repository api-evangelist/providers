---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
api_count: 1
apis:
- description: Public REST API for accessing prompts, categories, users and stats.
  name: Wikiprompt API
  slug: wikiprompt-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/wikiprompt-org/plans/wikiprompt-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wikiprompt-org-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/wikiprompt-org/llms/wikiprompt-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wikiprompt-org-llms.txt
- group: other
  href: https://artifacts.apis.io/wikiprompt-org/hosts/wikiprompt-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wikiprompt-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/wikiprompt-org/vendors/wikiprompt-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wikiprompt-org-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wikiprompt.org/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.wikiprompt.org/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wikiprompt.org/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.wikiprompt.org/pricing
- group: start
  title: ''
  type: Login
  url: https://www.wikiprompt.org/login
- group: company
  title: ''
  type: Blog
  url: https://www.wikiprompt.org/blog
- group: auth
  href: https://artifacts.apis.io/wikiprompt-org/security/wikiprompt-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wikiprompt-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wikiprompt.org/
created: '2026-11-28'
description: Wikiprompt is a collaborative encyclopedia of AI prompts, offering a searchable library of user‑submitted prompts across many large language models and generative tools. It provides browsing, categorisation, and benchmarking of prompts, with community contributions and open datasets. The platform also hosts an API, open dataset, and tools for developers to integrate prompt data into their applications.
image: https://www.wikiprompt.org/opengraph-image.jpg?80c04d409c7a594c
layout: provider
modified: '2026-11-28'
name: Wikiprompt
nav: Providers
network: true
overview: 'Wikiprompt is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Prompts, Prompt encyclopedia, AI Tools, and Open Dataset.


  Wikiprompt''s developer surface includes pricing, engineering blog, and 10 more developer resources.'
plans:
- name: Wikiprompt Plans Pricing
  plan_count: 1
  slug: wikiprompt-org-plans-pricing
random_paper: 3
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 19.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.73
  coverage:
    artifact_dirs: 12
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.7
  provenance:
    mcp: derived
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
  name: Wikiprompt Domain Security
  slug: wikiprompt-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wikiprompt-org
tags:
- AI Prompts
- Prompt encyclopedia
- AI Tools
- Open Dataset
website: https://wikiprompt.org/
---
