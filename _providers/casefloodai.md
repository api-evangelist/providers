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
- description: API not publicly documented
  name: Caseflood API
  slug: caseflood-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/casefloodai/hosts/casefloodai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/casefloodai-hosts.yml
- group: other
  href: https://artifacts.apis.io/casefloodai/vendors/casefloodai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/casefloodai-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.caseflood.ai/privacy/
- group: auth
  href: https://artifacts.apis.io/casefloodai/security/casefloodai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/casefloodai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://caseflood.ai
coverage:
  checked: '2026-12-13'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract discovered on any host.
  evidence:
  - status: 404
    url: https://api.caseflood.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-13'
description: Caseflood.ai provides an operating system for high‑volume intake teams, using AI agents to automatically dial, nurture, and close leads. The platform claims to increase signed cases by up to 94% while reducing acquisition costs, handling over 114,000 intake calls per month, and supporting teams across multiple states. Backed by Y Combinator, it offers scheduling, live assistance, and AI‑driven outreach across channels, aiming to boost profit without additional marketing spend.
image: https://www.caseflood.ai/opengraph-image-pwu6ef.jpg?opengraph-image.0dzs204h8fugz.jpg?dpl=dpl_2fFcVttLvNfCHLiQUJ7zpRRKzj59
layout: provider
modified: '2026-12-13'
name: Caseflood.ai
nav: Providers
network: true
overview: Caseflood.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Lead Generation, Sales Automation, and Software-as-a-Service.
random_paper: 26
score:
  band: minimal
  composite: 5.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.37
      facet: regulatory
      mean: 15.1
      score: 6.0
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.16
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 5.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Caseflood.ai Domain Security
  slug: casefloodai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: casefloodai
tags:
- Company
- Artificial Intelligence
- Lead Generation
- Sales Automation
- Software-as-a-Service
website: https://caseflood.ai
---
