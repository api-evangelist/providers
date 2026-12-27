---
access_model:
  confidence: medium
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/atlier-ai/plans/atlier-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/atlier-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/atlier-ai/llms/atlier-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/atlier-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/atlier-ai/well-known/atlier-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/atlier-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/atlier-ai/hosts/atlier-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/atlier-ai-hosts.yml
- group: auth
  href: https://artifacts.apis.io/atlier-ai/security/atlier-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atlier-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://atlier.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://atlier.ai/guide
- group: commercial
  title: ''
  type: Pricing
  url: https://atlier.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://atlier.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://atlier.ai/privacy
- group: auth
  title: ''
  type: Trust
  url: https://atlier.ai/trust
- group: operate
  title: ''
  type: Support
  url: https://atlier.ai/support
- group: start
  title: ''
  type: DeveloperPortal
  url: https://atlier.ai/for-agents
- group: other
  title: ''
  type: OperatingContract
  url: https://atlier.ai/contract
- group: agent
  title: ''
  type: LLMs
  url: https://atlier.ai/llms.txt
- group: commercial
  href: https://artifacts.apis.io/atlier-ai/terms/atlier-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/atlier-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/atlier-ai/privacy/atlier-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/atlier-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/atlier-ai/eligibility/atlier-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/atlier-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/atlier-ai/ai-preferences/atlier-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/atlier-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/atlier-ai/data-license/atlier-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/atlier-ai-data-license.yml
coverage:
  checked: '2026-11-02'
  detail: Public website provides documentation but no machine‑readable API contract was found; all spec endpoints returned 401 unauthorized.
  evidence:
  - status: 401
    url: https://atlier.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: Project Desk by Atlier is an AI‑first work‑management desk that provides a shared memory across AI sessions, keeping projects, queues, and handoffs truthful as agents do the work. Built and operated by Wilds, Inc., an independent company in Massachusetts, USA, it offers a beta‑stage product with transparent Terms of Service, Privacy Policy, and Trust & data‑handling pages. Users bring their own AI (Claude, Codex, etc.) and are never charged for agents; the service is free for solo builders and charges only for human seats in team plans.
layout: provider
modified: '2026-11-01'
name: Atlier
nav: Providers
network: true
overview: 'Atlier is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Project Management, Software-as-a-Service, Collaboration, and Productivity.


  Atlier''s developer surface includes documentation, pricing, support, and 17 more developer resources.'
plans:
- name: Atlier Plans Pricing
  plan_count: 2
  slug: atlier-ai-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: Atlier Rate Limits
  slug: atlier-ai-rate-limits
score:
  band: emerging
  composite: 23.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 22.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.26
  coverage:
    artifact_dirs: 26
    catalog_earned: 33.0
    catalog_earned_first_party: 8.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.3
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/atlier-ai/atlier-ai-2026-12-08T193155.png
security:
- kind: authentication
  name: Atlier Authentication
  slug: atlier-ai-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Atlier Domain Security
  slug: atlier-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: atlier-ai
tags:
- Artificial Intelligence
- Project Management
- Software-as-a-Service
- Collaboration
- Productivity
- Beta
website: https://atlier.ai/
---
