---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    cli: false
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
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/axonagentic-ai/llms/axonagentic-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/axonagentic-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/axonagentic-ai/hosts/axonagentic-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/axonagentic-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/axonagentic-ai/vendors/axonagentic-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/axonagentic-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/axonagentic-ai/security/axonagentic-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/axonagentic-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://axonagentic.ai/
- group: company
  title: ''
  type: Blog
  url: https://axonagentic.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://axonagentic.ai/contact
coverage:
  checked: '2026-11-02'
  detail: All attempted OpenAPI spec URLs returned 403 Access Denied and no documentation host is present.
  evidence:
  - status: 403
    url: https://axonagentic.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-02'
description: Axon Agentic provides verification-first AI consulting for life sciences and biotech, focusing on regulated domains. Leveraging multi-agent systems, context engineering, and proven frameworks, the company delivers scientific-grade AI solutions with benchmarked accuracy, transparent validation, and verifiable evidence. Services include design of production-ready AI systems, fixed-scope engagements, and custom prototypes that avoid black-box approaches.
image: https://axonagentic.ai/og-image.png
layout: provider
modified: '2026-11-02'
name: Axon Agentic
nav: Providers
network: true
overview: 'Axon Agentic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Life Sciences, Consulting, Verification-first, and Multi-Agent Systems.


  Axon Agentic''s developer surface includes engineering blog, support, and 5 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 12.1
      score: 1.7
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.38
  coverage:
    artifact_dirs: 21
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.4
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/axonagentic-ai/axonagentic-ai-2026-12-08T193554.png
security:
- kind: authentication
  name: Axon Agentic Authentication
  slug: axonagentic-ai-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Axon Agentic Domain Security
  slug: axonagentic-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: axonagentic-ai
tags:
- Artificial Intelligence
- Life Sciences
- Consulting
- Verification-first
- Multi-Agent Systems
- Biotechnology
website: https://axonagentic.ai/
---
