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
  href: https://artifacts.apis.io/zsetup-com/llms/zsetup-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zsetup-com-llms.txt
- group: other
  href: https://artifacts.apis.io/zsetup-com/hosts/zsetup-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zsetup-com-hosts.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zsetup
- group: auth
  href: https://artifacts.apis.io/zsetup-com/security/zsetup-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zsetup-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zsetup.com/
- group: docs
  title: ''
  type: Documentation
  url: https://zsetup.com/about
- group: company
  title: ''
  type: Blog
  url: https://zsetup.com/blog
- group: operate
  title: ''
  type: Contact
  url: https://zsetup.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zsetup.com/privacy
coverage:
  checked: '2026-11-29'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider’s hosts despite probing common spec endpoints.
  evidence:
  - status: 404
    url: https://api.zsetup.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-29'
description: Zsetup is a Zoho implementation, integration, and support partner operating as Roman Shostak LLC in Sharjah, UAE. They help teams implement Zoho CRM, connect tools, automate workflows, and build custom Zoho tools. Services include CRM implementation, integration, automation, support, migration, reporting, and AI assistants like AskInCRM and LeadFilter. The company has 15 years of Zoho experience and offers consulting, data work, and ongoing maintenance.
image: https://zsetup.com/brand/social-default.png
layout: provider
modified: '2026-11-29'
name: Zsetup
nav: Providers
network: true
overview: 'Zsetup is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Zoho implementation, Zoho Integration, Zoho support, CRM automation, and Workflow Automation.


  Zsetup''s developer surface includes documentation, engineering blog, and 7 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 10.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.8
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Zsetup Domain Security
  slug: zsetup-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zsetup-com
tags:
- Zoho implementation
- Zoho Integration
- Zoho support
- CRM automation
- Workflow Automation
- Platform Integration
website: https://zsetup.com/
---
