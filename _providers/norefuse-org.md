---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
- description: OpenAI‑compatible API providing eight uncensored large language models.
  name: No Refuse API
  slug: no-refuse-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/norefuse-org/plans/norefuse-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/norefuse-org-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/norefuse-org/llms/norefuse-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/norefuse-org-llms.txt
- group: other
  href: https://artifacts.apis.io/norefuse-org/hosts/norefuse-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/norefuse-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/norefuse-org/vendors/norefuse-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/norefuse-org-vendors.yml
- group: auth
  href: https://artifacts.apis.io/norefuse-org/security/norefuse-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/norefuse-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://norefuse.org/
- group: docs
  title: ''
  type: Documentation
  url: https://api.norefuse.org/v1
- group: commercial
  title: ''
  type: Pricing
  url: https://norefuse.org/uncensored-ai-api-pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://norefuse.org/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://norefuse.org/privacy
- group: operate
  title: ''
  type: Contact
  url: https://norefuse.org/contact
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://norefuse.org/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-06'
description: No Refuse provides an uncensored AI playground and OpenAI‑compatible API offering eight abliterated large language models. Users can test models directly in the browser with free daily runs or obtain API keys for pay‑per‑token access, with pricing starting at $0.05 per million tokens and optional 30‑day passes. The service emphasizes zero‑filter responses for security audits, creative writing, and technical tasks, and supplies a developer console at api.norefuse.org.
image: https://img.norefuse.org/s_420o0l6j6t4t0q/share.de78ededaf.png
layout: provider
modified: '2026-12-06'
name: No Refuse
nav: Providers
network: true
overview: 'No Refuse is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Uncensored, and LLM.


  No Refuse''s developer surface includes documentation, pricing, and 9 more developer resources.'
plans:
- name: No Refuse Plans Pricing
  plan_count: 4
  slug: norefuse-org-plans-pricing
random_paper: 4
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 18.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.43
  coverage:
    artifact_dirs: 8
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: No Refuse Domain Security
  slug: norefuse-org-domain-security
  summary_line: TLSv1.3
slug: norefuse-org
tags:
- Company
- Artificial Intelligence
- Uncensored
- LLM
website: https://norefuse.org/
---
