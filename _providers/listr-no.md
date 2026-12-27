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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/listr-no/llms/listr-no-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/listr-no-llms.txt
- group: agent
  href: https://artifacts.apis.io/listr-no/well-known/listr-no-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/listr-no-well-known.yml
- group: other
  href: https://artifacts.apis.io/listr-no/hosts/listr-no-hosts.yml
  title: ''
  type: Hosts
  url: hosts/listr-no-hosts.yml
- group: other
  href: https://artifacts.apis.io/listr-no/vendors/listr-no-vendors.yml
  title: ''
  type: Vendors
  url: vendors/listr-no-vendors.yml
- group: auth
  href: https://artifacts.apis.io/listr-no/security/listr-no-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/listr-no-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://listr.no/
- group: docs
  title: ''
  type: Documentation
  url: https://www.listr.no/om
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.listr.no/om#personvern
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://listr.no/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.listr.no/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-17'
  detail: Provider's API page returns HTML rendered by Next.js with no machine‑readable spec discovered.
  evidence:
  - status: 200
    url: https://www.listr.no/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-17'
description: Listr, operated by Bluebox AS, provides public short‑selling positions, insider‑trading data and analyst reports for Norwegian stocks. It aggregates data from Finanstilsynet and Euronext Oslo, updating every 2‑30 minutes, and offers free access without account or OAuth.
image: https://www.listr.no/nb/opengraph-image/forside?ebd82ddda7c4f7b7
layout: provider
modified: '2026-11-17'
name: Listr
nav: Providers
network: true
overview: 'Listr is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Short Selling, Norwegian, and Data.


  Listr''s developer surface includes documentation and 9 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 11.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.05
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 15.6
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.0
  provenance: null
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
screenshot: https://apis.io/screenshots/listr-no/listr-no-2026-12-08T224928.png
security:
- kind: domain-security
  name: Listr Domain Security
  slug: listr-no-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: listr-no
tags:
- Company
- Finance
- Short Selling
- Norwegian
- Data
website: https://listr.no/
---
