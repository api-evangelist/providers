---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Machine-readable contract endpoint providing tool list for FaceRuler.
  name: FaceRuler MCP API
  slug: faceruler-mcp-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/faceruler-com/plans/faceruler-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/faceruler-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/faceruler-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/faceruler-com/llms/faceruler-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/faceruler-com-llms.txt
- group: other
  href: https://artifacts.apis.io/faceruler-com/hosts/faceruler-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/faceruler-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/faceruler-com/vendors/faceruler-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/faceruler-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://faceruler.com/guides
- group: auth
  href: https://artifacts.apis.io/faceruler-com/security/faceruler-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/faceruler-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://faceruler.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://faceruler.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://faceruler.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://faceruler.com/terms-of-service
- group: company
  title: ''
  type: Blog
  url: https://faceruler.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/faceruler
- group: commercial
  href: https://artifacts.apis.io/faceruler-com/terms/faceruler-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/faceruler-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/faceruler-com/privacy/faceruler-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/faceruler-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/faceruler-com/eligibility/faceruler-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/faceruler-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/faceruler-com/ai-preferences/faceruler-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/faceruler-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/faceruler-com/data-license/faceruler-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/faceruler-com-data-license.yml
coverage:
  checked: '2026-11-07'
  detail: The FaceRuler site provides public documentation but no machine‑readable OpenAPI, GraphQL, AsyncAPI, or other contract.
  evidence:
  - status: 200
    url: https://faceruler.com/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: FaceRuler is a free, privacy‑first face rating instrument that provides an instant attractiveness score, percentile, face shape, and a detailed 8‑metric breakdown. Users upload a single photo with no sign‑up and receive a rating on a public scale, fully explained and designed for transparency.
image: https://faceruler.com/_next/image?url=%2Flogo.png&w=256&q=75
layout: provider
modified: '2026-11-07'
name: FaceRuler
nav: Providers
network: true
overview: 'FaceRuler is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Face Rating, Attractiveness, Artificial Intelligence, Privacy, and Free.


  FaceRuler''s developer surface includes documentation, pricing, engineering blog, and 15 more developer resources.'
plans:
- name: FaceRuler Plans Pricing
  plan_count: 5
  slug: faceruler-com-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: FaceRuler Rate Limits
  slug: faceruler-com-rate-limits
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 15.1
      score: 4.5
      weight: 0.15
    base: 21.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.41
  coverage:
    artifact_dirs: 29
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 12.1
    discoverability: 73.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.4
  provenance:
    conformance: unknown
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: FaceRuler Authentication
  slug: faceruler-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: FaceRuler Domain Security
  slug: faceruler-com-domain-security
  summary_line: TLSv1.3
slug: faceruler-com
tags:
- Face Rating
- Attractiveness
- Artificial Intelligence
- Privacy
- Free
website: https://faceruler.com/
---
