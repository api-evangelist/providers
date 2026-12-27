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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 10.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/3lgrouptechnology-com/plans/3lgrouptechnology-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/3lgrouptechnology-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/3lgrouptechnology-com/llms/3lgrouptechnology-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/3lgrouptechnology-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/3lgrouptechnology-com/well-known/3lgrouptechnology-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/3lgrouptechnology-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/3lgrouptechnology-com/hosts/3lgrouptechnology-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/3lgrouptechnology-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/3lgrouptechnology-com/security/3lgrouptechnology-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/3lgrouptechnology-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://3lgrouptechnology.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://3lgrouptechnology.com/pricing.html
coverage:
  checked: '2026-10-31'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found at the provider's API host.
  evidence:
  - status: 404
    url: https://api.3lgrouptechnology.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-31'
description: 3L-Group Technology provides AI‑assistant‑driven physical mail and fax services, allowing users to send letters, faxes, and other documents through natural language commands. The platform handles printing, postage, and delivery, offering transparent pricing per letter or fax, and integrates with popular AI assistants. It emphasizes trust, audit trails, and easy payment methods, targeting both individuals and businesses needing automated mailing solutions.
layout: provider
modified: '2026-10-31'
name: 3L-Group Technology
nav: Providers
network: true
overview: '3L-Group Technology is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Mail, Fax, and Print‑mail.


  3L-Group Technology''s developer surface includes pricing and 6 more developer resources.'
plans:
- name: 3L-Group Technology Plans Pricing
  plan_count: 2
  slug: 3lgrouptechnology-com-plans-pricing
random_paper: 4
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 15.1
      score: 5.2
      weight: 0.15
    base: 9.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.91
  coverage:
    artifact_dirs: 11
    catalog_earned: 28.0
    catalog_earned_first_party: 8.0
    catalog_gap: 87.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 42.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/3lgrouptechnology-com/3lgrouptechnology-com-2026-12-08T090545.png
security:
- kind: domain-security
  name: 3L-Group Technology Domain Security
  slug: 3lgrouptechnology-com-domain-security
  summary_line: TLSv1.3
slug: 3lgrouptechnology-com
tags:
- Artificial Intelligence
- Mail
- Fax
- Print‑mail
website: https://3lgrouptechnology.com/
---
