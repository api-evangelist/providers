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
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-20'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/vidagent-org/plans/vidagent-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vidagent-org-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/vidagent-org/llms/vidagent-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vidagent-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/vidagent-org/well-known/vidagent-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vidagent-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/vidagent-org/hosts/vidagent-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vidagent-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/vidagent-org/vendors/vidagent-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vidagent-org-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vidagent.org/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://vidagent.org/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vidagent.org/privacy-policy
- group: auth
  href: https://artifacts.apis.io/vidagent-org/security/vidagent-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vidagent-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vidagent.org
- group: docs
  title: ''
  type: Documentation
  url: https://vidagent.org/mcp-server
- group: commercial
  title: ''
  type: Pricing
  url: https://vidagent.org/pricing
coverage:
  checked: '2026-12-13'
  detail: The provider's website returns HTML and no machine‑readable API docs; attempts to fetch OpenAPI files and well‑known documents all return 404.
  evidence:
  - status: 200
    url: https://vidagent.org/
  - status: 404
    url: https://vidagent.org/openapi.json
  - status: 404
    url: https://vidagent.org/.well-known/agent-card.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-13'
description: vidagent.org provides an AI‑powered video automation platform designed for faceless YouTube channels. It offers a remote MCP (Media Control Protocol) server at https://vidagent.org/mcp where developers can initialize sessions via OAuth 2.1 and API keys. The service enables automated season runs using Claude or ChatGPT, targeting video creation, editing, and publishing workflows without human presenters. Documentation and setup guides are available on the site, and the platform aims to simplify content generation for creators seeking scalable, AI‑driven video production.
image: https://vidagent.org/og.jpg
layout: provider
modified: '2026-12-13'
name: vidagent.org
nav: Providers
network: true
overview: 'vidagent.org is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Video, Automation, and YouTube.


  vidagent.org''s developer surface includes support, documentation, pricing, and 9 more developer resources.'
plans:
- name: vidagent.org Plans Pricing
  plan_count: 10
  slug: vidagent-org-plans-pricing
random_paper: 23
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 15.1
      score: 14.7
      weight: 0.15
    base: 18.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.5
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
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
    score: 14.7
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: vidagent.org Domain Security
  slug: vidagent-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vidagent-org
tags:
- Company
- Artificial Intelligence
- Video
- Automation
- YouTube
website: https://vidagent.org
---
