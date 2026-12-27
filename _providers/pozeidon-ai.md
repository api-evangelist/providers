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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Pozeidon provides an AI platform for ad network user acquisition automation. Documentation is available at the guides page.
  name: Pozeidon API
  slug: pozeidon-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/pozeidon-ai/vendors/pozeidon-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pozeidon-ai-vendors.yml
- group: agent
  href: https://artifacts.apis.io/pozeidon-ai/llms/pozeidon-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pozeidon-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/pozeidon-ai/well-known/pozeidon-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pozeidon-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/pozeidon-ai/hosts/pozeidon-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pozeidon-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pozeidon.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pozeidon.ai/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://www.pozeidon.ai/guides/manage-ad-creatives-across-ad-networks
- group: auth
  href: https://artifacts.apis.io/pozeidon-ai/security/pozeidon-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pozeidon-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pozeidon.ai/
coverage:
  checked: '2026-11-21'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite public documentation.
  evidence:
  - status: 200
    url: https://www.pozeidon.ai/guides/manage-ad-creatives-across-ad-networks
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: Pozeidon, engineered by Bubbleye Ltd., offers an enterprise‑grade AI platform that orchestrates user acquisition across every major ad network. It provides a visual interface, job system, and Creative Copilot agents for Meta, Google, AppLovin, Unity, TikTok, and more, enabling teams to automate campaign creation, budgeting, and optimization with transparent audit trails. Backed by institutional VC funding and a decade of marketing automation expertise, Pozeidon delivers data‑driven insights, cross‑network reporting, and secure, controllable AI assistance for modern marketers.
image: https://www.pozeidon.ai/pozeidon-og.jpg
layout: provider
modified: '2026-11-21'
name: Pozeidon
nav: Providers
network: true
overview: 'Pozeidon is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Marketing, Artificial Intelligence, Advertising, Automation, and Enterprise.


  Pozeidon''s developer surface includes documentation and 8 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.45
      facet: regulatory
      mean: 15.1
      score: 12.1
      weight: 0.15
    base: 11.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.24
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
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
  previous_composite: 11.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pozeidon Domain Security
  slug: pozeidon-ai-domain-security
  summary_line: TLSv1.3
slug: pozeidon-ai
tags:
- Marketing
- Artificial Intelligence
- Advertising
- Automation
- Enterprise
website: https://pozeidon.ai/
---
