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
  score: 21.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/quillm-ai/plans/quillm-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quillm-ai-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/quillm-ai/security/quillm-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/quillm-ai-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/quillm-ai/well-known/quillm-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/quillm-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/quillm-ai/hosts/quillm-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/quillm-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/quillm-ai/vendors/quillm-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/quillm-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/quillm-ai/security/quillm-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/quillm-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/quillm-ai/security/quillm-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quillm-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://quillm.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://quillm.ai/pricing
- group: start
  title: ''
  type: Demo
  url: https://quillm.ai/demo
- group: start
  title: ''
  type: Login
  url: https://quillm.ai/login
- group: other
  title: ''
  type: Connect
  url: https://quillm.ai/connect
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://quillm.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://quillm.ai/terms
coverage:
  checked: '2026-11-22'
  detail: The provider's website offers no machine‑readable API specification despite having pricing and documentation pages.
  evidence:
  - status: 200
    url: https://quillm.ai/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: Quillm is an AI‑driven collaborative workspace platform that lets teams create, share, and update dashboards, documents, and reports via natural language prompts. Built by Streamfog Inc., it integrates with major LLMs such as ChatGPT, Claude, and Gemini, allowing users to ask AI agents to generate and maintain content without needing separate accounts. The service offers a free plan, real‑time data updates, and seamless linking to external tools, positioning itself as a unified hub for AI‑augmented knowledge management.
layout: provider
modified: '2026-11-22'
name: Quillm
nav: Providers
network: true
overview: 'Quillm is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Collaboration, Dashboards, Workspace, and LLM.


  Quillm''s developer surface includes pricing and 13 more developer resources.'
plans:
- name: Quillm Plans Pricing
  plan_count: 3
  slug: quillm-ai-plans-pricing
random_paper: 27
score:
  band: emerging
  composite: 19.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.24
      facet: regulatory
      mean: 15.1
      score: 23.4
      weight: 0.15
    base: 18.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.28
  coverage:
    artifact_dirs: 8
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Quillm Domain Security
  slug: quillm-ai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Quillm Vulnerability Disclosure
  slug: quillm-ai-vulnerability-disclosure
  summary_line: no policy recorded
slug: quillm-ai
tags:
- Artificial Intelligence
- Collaboration
- Dashboards
- Workspace
- LLM
website: https://quillm.ai/
---
