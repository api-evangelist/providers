---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 22.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: PresenterPrep provides an API for managing presentations, recordings, and AI feedback. Details are described on the pricing page.
  name: PresenterPrep API
  slug: presenterprep-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/presenterprep-com/plans/presenterprep-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/presenterprep-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/presenterprep-com/llms/presenterprep-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/presenterprep-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/presenterprep-com/mcp/presenterprep-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/presenterprep-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/presenterprep-com/well-known/presenterprep-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/presenterprep-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/presenterprep-com/hosts/presenterprep-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/presenterprep-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/presenterprep-com/vendors/presenterprep-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/presenterprep-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://presenterprep.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://presenterprep.com/privacy
- group: company
  title: ''
  type: Website
  url: https://presenterprep.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://presenterprep.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://presenterprep.com/blog
- group: auth
  href: https://artifacts.apis.io/presenterprep-com/security/presenterprep-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/presenterprep-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://presenterprep.com/
coverage:
  checked: '2026-11-21'
  detail: Pricing page provides API overview but no OpenAPI or other machine‑readable contract is available.
  evidence:
  - status: 200
    url: https://presenterprep.com/pricing
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: PresenterPrep helps professionals rehearse their presentations by recording themselves reading a script, providing AI‑driven feedback on delivery, pacing, filler words, and overall impact. Users can practice before critical meetings, pitches, or fundraising events, ensuring they communicate clearly and confidently when it matters most.
image: https://presenterprep.com/og-default.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.presenterprep.com requiring OAuth.
  name: PresenterPrep MCP Server
  slug: presenterprep-com-mcp-yml
modified: '2026-11-21'
name: PresenterPrep
nav: Providers
network: true
overview: 'PresenterPrep is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Elevator pitch, Job interview, Presentation feedback, Software-as-a-Service, and Founders.


  PresenterPrep''s developer surface includes pricing, engineering blog, and 11 more developer resources.'
plans:
- name: PresenterPrep Plans Pricing
  plan_count: 1
  slug: presenterprep-com-plans-pricing
random_paper: 27
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 15.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.5
  coverage:
    artifact_dirs: 11
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PresenterPrep Domain Security
  slug: presenterprep-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: presenterprep-com
tags:
- Elevator pitch
- Job interview
- Presentation feedback
- Software-as-a-Service
- Founders
website: https://presenterprep.com/
---
