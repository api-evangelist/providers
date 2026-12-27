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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: design
  href: https://artifacts.apis.io/twyn-life/conformance/twyn-life-conformance.yml
  title: ''
  type: Conformance
  url: conformance/twyn-life-conformance.yml
- group: agent
  href: https://artifacts.apis.io/twyn-life/llms/twyn-life-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/twyn-life-llms.txt
- group: agent
  href: https://artifacts.apis.io/twyn-life/well-known/twyn-life-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/twyn-life-well-known.yml
- group: other
  href: https://artifacts.apis.io/twyn-life/hosts/twyn-life-hosts.yml
  title: ''
  type: Hosts
  url: hosts/twyn-life-hosts.yml
- group: other
  href: https://artifacts.apis.io/twyn-life/vendors/twyn-life-vendors.yml
  title: ''
  type: Vendors
  url: vendors/twyn-life-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://twyn.life/terms
- group: start
  title: ''
  type: SignUp
  url: https://twyn.life/auth/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://twyn.life/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://twyn.life/guides/ai-health-data-europe
- group: start
  title: ''
  type: GettingStarted
  url: https://twyn.life/for-ai-agents
- group: auth
  href: https://artifacts.apis.io/twyn-life/security/twyn-life-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/twyn-life-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://twyn.life/
coverage:
  checked: '2026-11-27'
  detail: The site provides no public API documentation or machine‑readable contract and no developer program is advertised.
  evidence:
  - status: 200
    url: https://twyn.life
  reason: no-developer-program
  state: none
created: '2026-11-27'
description: twyn builds personal health data infrastructure for quantified‑self, longevity, and AI‑agent workflows. It aggregates labs, medical records, wearables, supplements, DNA, notes, and goals into a structured source of truth, offering AI‑driven insights while ensuring data sovereignty and EU‑based storage. Users can export or delete their data at any time, and the platform integrates with AI assistants like Claude, ChatGPT, or any MCP assistant via simple linking.
image: https://twyn.life/opengraph-image
layout: provider
modified: '2026-11-27'
name: twyn
nav: Providers
network: true
overview: 'twyn is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Artificial Intelligence, Personal Data, Longevity, and Quantified Self.


  twyn''s developer surface includes signup flow, documentation, getting-started guide, and 9 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 12.1
      score: 13.1
      weight: 0.15
    base: 13.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.75
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.8
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: twyn Domain Security
  slug: twyn-life-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: twyn-life
tags:
- Health
- Artificial Intelligence
- Personal Data
- Longevity
- Quantified Self
website: https://twyn.life/
---
