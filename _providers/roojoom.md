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
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Roojoom API documentation
  name: Roojoom API
  slug: roojoom-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/roojoom/llms/roojoom-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/roojoom-llms.txt
- group: agent
  href: https://artifacts.apis.io/roojoom/well-known/roojoom-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/roojoom-well-known.yml
- group: other
  href: https://artifacts.apis.io/roojoom/hosts/roojoom-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/roojoom-hosts.yml
- group: other
  href: https://artifacts.apis.io/roojoom/vendors/roojoom-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/roojoom-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/roojoom
- group: auth
  href: https://artifacts.apis.io/roojoom/security/roojoom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roojoom-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.roojoom.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.roojoom.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.roojoom.com/terms-of-use
- group: operate
  title: ''
  type: Contact
  url: https://www.roojoom.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.roojoom.com/blog
coverage:
  checked: '2026-12-20'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract was found at the API host despite probing common spec URLs.
  evidence:
  - status: no-response
    url: https://api.roojoom.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Roojoom is an AI-driven platform that automates customer service interactions across omni‑channel touchpoints. By integrating autonomous agents with back‑office systems, it reduces manual handoffs, improves case handling speed, and ensures policy compliance for enterprise clients. The solution combines generative AI, real‑time context retention, and governance safeguards to deliver scalable, end‑to‑end customer journey automation.
image: https://static.wixstatic.com/media/7601e2_ed2b7d901c834cbf99777e27d614af48%7Emv2.png/v1/fit/w_2500,h_1330,al_c/7601e2_ed2b7d901c834cbf99777e27d614af48%7Emv2.png
layout: provider
modified: '2026-12-20'
name: Roojoom
nav: Providers
network: true
overview: 'Roojoom is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Customer Service, Automation, and Enterprise.


  Roojoom''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 11.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.83
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 75.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Roojoom Domain Security
  slug: roojoom-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: roojoom
tags:
- Company
- Artificial Intelligence
- Customer Service
- Automation
- Enterprise
website: https://www.roojoom.com
---
